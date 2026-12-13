# TELEMAX

TELEMAX это настраиваемый Telegram бот, который позволяет перенаправить важный трафик из национального мессенджера MAX в Telegram.

![telemax](assets/logo.png)

---

## Краткое содержание
Из-за активной попытки государства построить суверенную интернет инфраструктуру многих школьников, студентов и других россиян заставили зарегистрироваться в MAX. Однако, для полноценного использования он всё ещё сильно уступает заблокированному Telegram, из-за чего многие граждане не хотят уходить с привычного мессенджера. Процесс замещения оказался напорным, на MAX завязано множество государственных приложений, так что полностью обходить его стороной становится сложнее. TELEMAX - оптимальное решение. Он переносит весь необходимый функционал из MAX прямо в Telegram через бота, которого вы легко можете создать и настроить сами.

**TELEMAX умеет:**
* перехватывать коды подтверждения
* переотправлять сообщения безопасности
* принимает для входа изображение QR кода

![telemax](assets/chat.png)

---

## Настройка

Перед этим обязательно создайте бота в @BotFather, сохраните его токен и отправьте команду /start, чтобы он вас увидел.

### Настройте файл среды: .env

```env
# вставьте токен своего бота из @BotFather, а так же свой тг айдишник
TG_BOT_TOKEN=ваш_бот_токен
TG_ADMIN_ID=ваш_телеграм_айди

# опционально: если размещаете на российском VDS, то там без прокси может не сработать
# TELEGRAM_PROXY_URL=https://{домен}/bot{0}/{1}
# TELEGRAM_PROXY_FILE_URL=https://{домен}/file/bot{0}/{1}

# опционально: можно также использовать socks5 прокси
# TELEGRAM_SOCKS_PROXY=socks5h://127.0.0.1:9050
```

<details>
<summary>Пример кода для Cloudflare Worker (если нужен прокси)</summary>

```javascript
export default {
  async fetch(request) {
    const url = new URL(request.url);
    url.hostname = 'api.telegram.org';

    const newRequest = new Request(url.toString(), {
      method: request.method,
      headers: request.headers,
      body: request.method === 'GET' || request.method === 'HEAD' ? null : request.body,
      redirect: 'follow'
    });

    return fetch(newRequest);
  }
};
```
</details>

---

## Установка

### Подключитесь на ваш сервер, перейдите в каталог, в который хотите разместить TELEMAX, перенесите туда compose.yml и .env и пропишите:

```bash
mkdir -p max_session && chown -R 1001:1001 max_session
docker compose up -d
# или этот вариант если используете podman как и я
podman-compose up -d
```

---

## Лицензия
[MIT](LICENSE)