import ipaddress

from django.conf import settings
from django.utils import translation


class ClientIPMiddleware:
    """Real visitor address behind the Cloudflare tunnel (TRUST_CF_IP=1).

    Without it every visitor has the tunnel's address: rate limits are shared by everybody and the audit log cannot
    tell visitors apart. Cloudflare always overwrites CF-Connecting-IP, so a visitor cannot forge it. Enable only
    where the API is reachable through Cloudflare alone.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if settings.TRUST_CF_IP:
            try:
                ip = str(ipaddress.ip_address(request.META.get("HTTP_CF_CONNECTING_IP", "").strip()))
            except ValueError:
                pass  # internal call (Next.js server, health check): keep the address as it is
            else:
                request.META["REMOTE_ADDR"] = request.META["HTTP_X_FORWARDED_FOR"] = ip
        return self.get_response(request)


class LanguageQueryMiddleware:
    """
    URL query ?lang=uz|ru|en bo'lsa shu tilni faollashtiradi.
    LocaleMiddleware'dan KEYIN turishi kerak (settings.py da shunday).
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        lang = request.GET.get("lang")
        if lang in {"uz", "ru", "en"}:
            translation.activate(lang)
            request.LANGUAGE_CODE = lang
        response = self.get_response(request)
        translation.deactivate()
        return response
