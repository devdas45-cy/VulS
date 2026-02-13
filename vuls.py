import argparse
import pyfiglet
from colorama import init, Fore
from core.utils import info, success
from core.crawler import Crawler
from core.reporter import save_report
from modules import sqli, xss, portscan, form_sqli, form_xss
import config

init(autoreset=True)


def banner():
    print(Fore.RED + pyfiglet.figlet_format("VulS"))
    print(Fore.YELLOW + "Advanced Web Vulnerability Scanner")
    print(Fore.YELLOW + "-" * 45 + "\n")


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="VulS - Advanced Web Vulnerability Scanner"
    )

    parser.add_argument("-u", "--url", required=True, help="Target URL")
    parser.add_argument("-d", "--depth", type=int, help="Crawl depth")
    parser.add_argument("-t", "--threads", type=int, help="Number of crawler threads")

    parser.add_argument("--no-port", action="store_true", help="Disable port scanning")
    parser.add_argument("--no-sqli", action="store_true", help="Disable SQL injection scanning")
    parser.add_argument("--no-xss", action="store_true", help="Disable XSS scanning")

    
   # Form detection master switch
    parser.add_argument("--forms", action="store_true", help="Enable form detection")

    # Form SQLi
    parser.add_argument("--form-sqli", dest="form_sqli", action="store_true", help="Enable SQL injection testing in forms")
    parser.add_argument("--no-form-sqli", dest="form_sqli", action="store_false", help="Disable SQL injection testing in forms")
    parser.set_defaults(form_sqli=False)

    # Form XSS
    parser.add_argument("--form-xss", dest="form_xss", action="store_true", help="Enable XSS testing in forms")
    parser.add_argument("--no-form-xss", dest="form_xss", action="store_false", help="Disable XSS testing in forms")
    parser.set_defaults(form_xss=False)

    return parser.parse_args()


def main():
    banner()

    args = parse_arguments()
    target = args.url

    
    if args.depth:
        config.MAX_DEPTH = args.depth

    if args.threads:
        config.MAX_THREADS = args.threads

    info(f"Target: {target}")
    info(f"Depth: {config.MAX_DEPTH}")
    info(f"Threads: {config.MAX_THREADS}")

    
    crawler = Crawler(target)
    urls = crawler.crawl()

    success(f"{len(urls)} URLs discovered.\n")

    results = {}

    
    for url in urls:
        page_results = {}

        
        if not args.no_sqli:
            sqli_result = sqli.scan(url)
            if sqli_result:
                page_results["SQLi"] = sqli_result

        
        if not args.no_xss:
            xss_result = xss.scan(url)
            if xss_result:
                page_results["XSS"] = xss_result

        
        if args.forms:

            if args.form_sqli:
                form_sqli_result = form_sqli.scan(url)
                if form_sqli_result:
                    page_results["FORM_SQLi"] = form_sqli_result

            if args.form_xss:
                form_xss_result = form_xss.scan(url)
                if form_xss_result:
                    page_results["FORM_XSS"] = form_xss_result

        if page_results:
            results[url] = page_results

    
    if not args.no_port:
        port_results = portscan.scan(target)
        if port_results:
            results["PORT_SCAN"] = port_results

    save_report(results, target)


if __name__ == "__main__":
    main()
