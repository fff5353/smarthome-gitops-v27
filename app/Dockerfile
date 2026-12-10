FROM python:3.12-alpine
LABEL org.bstu.course="RSIOT" \
      org.bstu.student.id="230262" \
      org.bstu.variant="27" \
      org.bstu.student.slug="230262-v27"

RUN addgroup -S appgrp -g 10001 && adduser -S appuser -u 10001 -G appgrp
WORKDIR /app
COPY app.py /app/app.py

ENV PORT=8107 \
    APP_NAME=alerts \
    APP_VERSION=0.1.0 \
    APP_NAMESPACE=gitops27 \
    STU_ID=230262 \
    STU_SLUG=230262-v27

EXPOSE 8107
USER 10001:10001
ENTRYPOINT ["python", "-u", "/app/app.py"]
