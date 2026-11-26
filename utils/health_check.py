"""Health check: pastikan aplikasi uji bisa diakses sebelum test berjalan."""
import time
import urllib.request
import urllib.error


def wait_for_app(url, retries=5, delay=2, timeout=5):
    """Mengembalikan True jika url merespons HTTP 200 dalam batas percobaan."""
    for attempt in range(1, retries + 1):
        try:
            with urllib.request.urlopen(url, timeout=timeout) as resp:
                if resp.status == 200:
                    print(f"[health] OK ({url}) percobaan ke-{attempt}")
                    return True
        except (urllib.error.URLError, ConnectionError, TimeoutError) as err:
            print(f"[health] percobaan {attempt}/{retries} gagal: {err}")
        time.sleep(delay)
    return False


if __name__ == "__main__":
    import sys
    from utils.config import BASE_URL
    sys.exit(0 if wait_for_app(BASE_URL) else 1)
