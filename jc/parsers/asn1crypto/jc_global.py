"""Settings the jc x509 parsers pass to the asn1crypto library"""
import threading


class _Settings(threading.local):
    # one copy per thread, so a parse() call in another thread can't change
    # the setting of a call that is still running
    quiet = False


settings = _Settings()
