FROM nginx:alpine

RUN apk add --no-cache iputils bind-tools \
    && addgroup -S webgroup \
    && adduser -S -G webgroup webuser \
    && mkdir -p /usr/share/nginx/html/uploads \
    && mkdir -p /tmp/client_temp /tmp/proxy_temp /tmp/fastcgi_temp /tmp/uwsgi_temp /tmp/scgi_temp \
    && chown -R webuser:webgroup /usr/share/nginx/html /var/cache/nginx /tmp

COPY nginx.conf /etc/nginx/nginx.conf
COPY html/ /usr/share/nginx/html/

USER webuser

EXPOSE 8080

CMD ["nginx", "-g", "daemon off;"]