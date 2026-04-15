%define		php_min_version 8.1
Summary:	Symfony Service Contracts - generic abstractions related to writing services
Name:		php-symfony-ServiceContracts
Version:	3.5.1
Release:	2
License:	MIT
Group:		Development/Languages/PHP
Source0:	https://github.com/symfony/service-contracts/archive/v%{version}/service-contracts-%{version}.tar.gz
# Source0-md5:	2562f97535a36b6a20efa5f9d95f7078
URL:		https://github.com/symfony/service-contracts
BuildRequires:	phpab
BuildRequires:	rpmbuild(macros) >= 1.610
Requires:	php(core) >= %{php_min_version}
Requires:	php(spl)
Requires:	php-dirs >= 1.6
Requires:	php-psr-container >= 1.1
Requires:	php-symfony-DeprecationContracts >= 2.5
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
A set of service-related abstractions extracted from the Symfony
components. They can be used to build on semantics that the Symfony
components rely on, such as service subscribers and resetable services.

%prep
%setup -q -n service-contracts-%{version}

%build
phpab -n -e '*/Test/*' -o autoload.php .

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{php_data_dir}/Symfony/Contracts/Service
cp -a *.php Attribute $RPM_BUILD_ROOT%{php_data_dir}/Symfony/Contracts/Service

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md LICENSE README.md
%dir %{php_data_dir}/Symfony/Contracts
%dir %{php_data_dir}/Symfony/Contracts/Service
%{php_data_dir}/Symfony/Contracts/Service/*.php
%{php_data_dir}/Symfony/Contracts/Service/Attribute
