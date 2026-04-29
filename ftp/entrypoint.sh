#!/bin/sh

mkdir -p /home/ftpuser/ftp
chown -R ftpuser:ftpgroup /home/ftpuser

exec /usr/sbin/vsftpd /etc/vsftpd/vsftpd.conf