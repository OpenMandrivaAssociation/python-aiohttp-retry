Name:		python-aiohttp-retry
Version:	2.9.1
Release:	1
Summary:	Simple retry client for aiohttp
License:	MIT
Group:		Development/Python
URL:		https://github.com/inyutin/aiohttp_retry
Source0:	aiohttp_retry-2.9.1.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)


%description
Simple retry client for aiohttp.

%prep
%setup -q -n aiohttp_retry-2.9.1

%files
%license LICENSE
%doc README.md
%{python_sitelib}/aiohttp_retry
%{python_sitelib}/aiohttp_retry-2.9.1.dist-info
