Name: cache-api
Version: 1.0
Release: 1%{?dist}
Summary: Flask caching proxy
License: Unspecified
BuildArch: noarch
Requires: python3, python3-flask, python3-redis, python3-requests, systemd
Source0: cache-api.py
Source1: cache-api.service

%description
Flask proxy that caches user records in Redis.

%install
install -Dm644 %{SOURCE0} %{buildroot}/usr/libexec/cache-api.py
install -Dm644 %{SOURCE1} %{buildroot}/usr/lib/systemd/system/cache-api.service

%files
/usr/libexec/cache-api.py
/usr/lib/systemd/system/cache-api.service
