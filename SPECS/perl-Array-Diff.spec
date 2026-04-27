Name:           perl-Array-Diff
Epoch:          1
Version:        0.09
Release:        1%{?dist}
Summary:        Find the differences between two arrays
Summary(ru):    Разница между двумя массивами

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Array-Diff
Source0:        https://cpan.metacpan.org/modules/by-module/Array/Array-Diff-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Algorithm::Diff) >= 1.19
BuildRequires:  perl(Class::Accessor::Fast)
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(Test::More)
BuildRequires:  perl(Test::Pod) >= 1.00
BuildRequires:  perl(Test::Pod::Coverage) >= 1.04
BuildRequires:  perl(base)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

%description
This module compares two arrays and returns the added or deleted elements in
two separate arrays. It's a simple wrapper around Algorithm::Diff. If you need
more complex array comparison tools, see Array::Compare.

%description -l ru
Array::Diff сравнивает два массива и возвращает элементы, которые были добавлены
и удалены, в виде двух отдельных массивов. Это простая обёртка над
Algorithm::Diff.

Если нужны более «богатые» инструменты сравнения массивов, посмотрите на
Array::Compare.

%prep
%setup -q -n Array-Diff-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%{__rm} -rf %{buildroot}

%{__make} pure_install DESTDIR=%{buildroot}

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%{__make} test

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1:0.09-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
