# Cache Lab

Репозиторий — https://github.com/oxvay/cache-lab

Proxy 192.168.8.134, PostgreSQL 192.168.8.135,
Backend 192.168.8.136, Redis 192.168.8.138.

![Backend отвечает с Proxy](screenshots/01-backend-curl.png)
![Первый запрос без кеша и повторный из кеша](screenshots/02-cache-curl.png)
![Прямой доступ к Backend заблокирован](screenshots/03-backend-blocked.png)
![Сервис Backend](screenshots/04-backend-systemd.png)
![Сервис Proxy](screenshots/05-proxy-systemd.png)
