#!/usr/bin/env python3
"""Virtual Host Enumerator – for CTFs and pentesting labs."""

import argparse
import hashlib
import requests
import concurrent.futures
import sys

def get_baseline(ip, port, domain, baseline_sub, tls):
    """Fetch the default vhost to establish a baseline size/hash."""
    proto = "https" if tls else "http"
    url = f"{proto}://{ip}:{port}"
    headers = {"Host": f"{baseline_sub}.{domain}"}
    r = requests.get(url, headers=headers, verify=False, timeout=10)
    return len(r.content), hashlib.md5(r.content).hexdigest()

def check_vhost(word, ip, port, domain, baseline_size, baseline_hash, tls):
    """Send a request with a fuzzed Host header and compare to baseline."""
    proto = "https" if tls else "http"
    url = f"{proto}://{ip}:{port}"
    headers = {"Host": f"{word}.{domain}"}
    try:
        r = requests.get(url, headers=headers, verify=False, timeout=10)
        content_len = len(r.content)
        content_hash = hashlib.md5(r.content).hexdigest()
        # Flag if size or hash differs from baseline
        if content_len != baseline_size or content_hash != baseline_hash:
            return word, content_len, r.status_code
    except requests.RequestException:
        pass
    return None

def main():
    parser = argparse.ArgumentParser(description="Virtual Host Enumerator")
    parser.add_argument("-i", "--ip", required=True, help="Target IP")
    parser.add_argument("-d", "--domain", required=True, help="Domain (e.g. machine.htb)")
    parser.add_argument("-w", "--wordlist", required=True, help="Wordlist file")
    parser.add_argument("-p", "--port", type=int, default=80, help="Port (default 80)")
    parser.add_argument("-b", "--baseline", default="www", help="Known subdomain (default www)")
    parser.add_argument("-t", "--threads", type=int, default=20, help="Threads (default 20)")
    parser.add_argument("-s", "--tls", action="store_true", help="Use HTTPS")
    args = parser.parse_args()

    words = [w.strip() for w in open(args.wordlist) if w.strip()]

    print(f"[*] Getting baseline from {args.baseline}.{args.domain}...")
    base_size, base_hash = get_baseline(args.ip, args.port, args.domain, args.baseline, args.tls)
    print(f"[*] Baseline → size: {base_size}, md5: {base_hash}")
    print(f"[*] Fuzzing {len(words)} entries with {args.threads} threads...\n")

    found = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.threads) as pool:
        futures = {
            pool.submit(check_vhost, w, args.ip, args.port, args.domain,
                         base_size, base_hash, args.tls): w
            for w in words
        }
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            if result:
                word, size, code = result
                found.append(result)
                print(f"[+] {word}.{args.domain} → {code} | size: {size}")

    print(f"\n[*] Done. Found {len(found)} virtual hosts.")

if __name__ == "__main__":
    import urllib3
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    main()   