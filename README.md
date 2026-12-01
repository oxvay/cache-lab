# Cache Lab

Proxy 192.168.8.134, PostgreSQL 192.168.8.135,
Backend 192.168.8.136, Redis 192.168.8.138.

**Backend отвечает на запрос с Lab-Proxy.**

![Ответ Backend с данными Charlie Davis](screenshots/01-backend-curl.png)

**Первый запрос заполняет кеш, повторный читает из него.**

![Ответы Proxy с cached false и cached true](screenshots/02-cache-curl.png)

**Прямой запрос с Lab-Redis к Backend завершается таймаутом.**

![Таймаут подключения к порту Backend](screenshots/03-backend-blocked.png)

**Сервис Backend запущен через systemd.**

![backend-api в состоянии active running](screenshots/04-backend-systemd.png)

**Сервис Proxy запущен через systemd, последние запросы вернули HTTP 200.**

![cache-api в состоянии active running и два ответа HTTP 200](screenshots/05-proxy-systemd.png)
