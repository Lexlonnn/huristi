import psutil
import time

class HeuristicDetective:
    def __init__(self):
        self.threshold_score = 60 # If score hits 60, we trigger the Kill-Switch

    def _normalize_name(self, token):
        value = (token or "").strip().lower()
        if value.endswith(".exe"):
            value = value[:-4]
        return value

    def _matches_suspects(self, proc, suspects):
        if not suspects:
            return True

        name = self._normalize_name(proc.info.get('name', ''))
        if name in suspects:
            return True

        # Fallback: match by executable basename when available.
        exe_path = ""
        try:
            exe_path = proc.exe()
        except Exception:
            exe_path = ""

        if exe_path:
            exe_name = self._normalize_name(exe_path.split('\\')[-1])
            if exe_name in suspects:
                return True

        return False

    def get_speed(self, proc):
        try:
            io_1 = proc.io_counters().write_bytes
            time.sleep(0.4)
            io_2 = proc.io_counters().write_bytes
            return (io_2 - io_1) / 1024
        except: return 0

    def analyze(self, suspect_apps=None):
        suspect_set = {
            self._normalize_name(item)
            for item in (suspect_apps or [])
            if (item or "").strip()
        }

        best = None
        for proc in psutil.process_iter(['pid', 'name', 'num_threads']):
            try:
                name = proc.info['name']
                threads = proc.info['num_threads']

                if not self._matches_suspects(proc, suspect_set):
                    continue

                score = 0
                speed = self.get_speed(proc)

                # 1. Thread Score (Max 50 points)
                if threads > 50:
                    score += 50
                elif threads > 15:
                    score += 30

                # 2. Write-rate score (Max 50 points)
                if speed > 5:
                    score += 50
                elif speed > 0.1:
                    score += 20

                print(f"[Analysis] {name} (PID: {proc.info['pid']}) | Score: {score}/100")

                if best is None or score > best['score']:
                    best = {
                        'pid': proc.info['pid'],
                        'name': name,
                        'num_threads': threads,
                        'score': score,
                    }
            except: continue

        if best and best['score'] >= self.threshold_score:
            print(f"!!! ALERT !!! High Risk Detected: {best['score']}/100")
            return True, best # Signal for Kill-Switch

        return False, None

if __name__ == "__main__":
    detective = HeuristicDetective()
    detective.analyze()