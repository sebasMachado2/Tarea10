FROM alpine:3.20

RUN apk add --no-cache python3 py3-pip \
    && pip3 install --break-system-packages pyftpdlib \
    && addgroup -S ftpgroup \
    && adduser -D -h /home/ftpuser -G ftpgroup ftpuser \
    && mkdir -p /home/ftpuser/ftp \
    && chown -R ftpuser:ftpgroup /home/ftpuser

COPY ftp_server.py /ftp_server.py

EXPOSE 2121 21100-21110

CMD ["python3", "/ftp_server.py"]