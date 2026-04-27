%define srcname           pip
%define python_wheel_dir  %{_datadir}/python-wheels
%define python_wheel_name %{srcname}-%{version}-py3-none-any.whl

Name:           python3-pip
Version:        25.3
Release:        1%{?dist}
Summary:        Python package installer
Summary(ru):    Утилита для управления пакетами Python (pip)
License:        MIT
URL:            https://pypi.org/project/pip/
Source0:        https://files.pythonhosted.org/packages/source/p/pip/%{srcname}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel
BuildRequires:  python3-xml

Requires:       python3
Requires:       python3-setuptools
Requires:       python3-xml

%description
pip is the Python package installer. It is used to install and manage software packages
written in Python from PyPI and other indexes, allowing users to install, upgrade and
remove packages.

%description -l ru
pip — стандартная система управления пакетами Python. Она используется для установки,
обновления и удаления пакетов из Python Package Index (PyPI) и других источников.

%package wheel
Summary:        Wheel artifact for python3-pip
Summary(ru):    Wheel-файл для python3-pip
Requires:       ca-certificates

%description -n %{name}-wheel
This subpackage ships the built wheel artifact for pip so it can be reused by builders
and offline environments.

%description -l ru -n %{name}-wheel
Подпакет содержит собранный wheel-файл pip для повторного использования на сборочных
контурах и в офлайн-средах.

%prep
%autosetup -p1 -n %{srcname}-%{version}

%build
pip3 wheel -w dist --no-cache-dir --no-build-isolation --no-deps $PWD

%install
pip3 install --ignore-installed --root %{buildroot} --no-index --find-links=dist pip

find %{buildroot}%{python3_sitelib} -type f -name '*.exe' -delete

mkdir -p %{buildroot}%{python_wheel_dir}
install -p dist/%{python_wheel_name} -t %{buildroot}%{python_wheel_dir}

%check
%{py3_test}

%files
%defattr(-,root,root)
%{python3_sitelib}/*
%{_bindir}/pip*

%files -n %{name}-wheel
%defattr(-,root,root)
%dir %{python_wheel_dir}
%{python_wheel_dir}/%{python_wheel_name}

%changelog
* Thu Jan 08 2026 NiceOS Team <niceos@ncsgp.ru> - 25.3
- UPDATE to 25.3
* Mon Mar 31 2025 Stanislav Belikov <sbelikov@ncsgp.ru> - 25.0.1-1
- Первая сборка для python3-pip