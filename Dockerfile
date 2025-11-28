# Dockerfile
FROM python:3.12-slim

RUN apt-get update && \
	apt-get install -y --no-install-recommends \
	curl \
	gnupg \
	&& curl -fsSL https://packages.microsoft.com/keys/microsoft.asc | \
	gpg --dearmor -o /usr/share/keyrings/microsoft-archive-keyring.gpg && \
	echo "deb [arch=amd64 signed-by=/usr/share/keyrings/microsoft-archive-keyring.gpg] https://packages.microsoft.com/debian/12/prod bookworm main" > /etc/apt/sources.list.d/mssql-release.list && \
	apt-get update && \
	ACCEPT_EULA=Y apt-get install -y \
	msodbcsql17 \
	mssql-tools && \
	rm -rf /var/lib/apt/lists/*

ENV PATH="/opt/mssql-tools/bin:${PATH}"

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
