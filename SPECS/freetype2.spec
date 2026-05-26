%bcond_with 32bit

Name:           freetype2
Version:        2.13.3
Release:        1%{?dist}
Summary:        FreeType 2 font rendering library
Summary(ru):    Библиотека FreeType 2 для рендеринга шрифтов
License:        FTL or GPL-2.0-only
URL:            http://www.freetype.org
Source0:        https://downloads.sourceforge.net/freetype/freetype-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Provides:       freetype = %{version}-%{release}

BuildRequires:  bash
BuildRequires:  glibc
BuildRequires:  libtool
BuildRequires:  pkg-config
BuildRequires:  zlib-devel

%description
FreeType 2 is a font rendering library that supports many font formats,
including TrueType, Type 1, CFF, OpenType, and others. It is used by many
graphics applications and operating systems to display text.

%description -l ru
Библиотека FreeType 2 предоставляет функции для рендеринга шрифтов, поддерживая
различные форматы шрифтов, такие как TrueType, Type 1, CFF, OpenType и другие.
Она используется в различных графических приложениях и операционных системах
для отображения текста.

%package devel
Summary:        Development files for FreeType 2 library
Summary(ru):    Разработка приложений с использованием библиотеки FreeType 2
Requires:       freetype2 = %{version}-%{release}
Requires:       zlib-devel
Requires:       libpng-devel
Requires:       brotli-devel
Provides:       freetype-devel = %{version}-%{release}
Provides:       freetype2-devel = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains headers and other development files needed to build
applications that use the FreeType 2 library.

%description -l ru -n %{name}-devel
Подпакет devel содержит файлы разработчика для библиотеки freetype2, включая
заголовочные файлы и библиотеки, необходимые для компиляции приложений,
использующих freetype2.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1 -n freetype-%{version}

sed -ri "s:.*(AUX_MODULES.*valid):\1:" modules.cfg &&

sed -r "s:.*(#.*SUBPIXEL_RENDERING) .*:\1:" \
    -i include/freetype/config/ftoption.h

%build
mkdir -pv build64
pushd build64
%if %{with bootstrap}
%configure64 --enable-freetype-config --disable-static --with-harfbuzz
%else
%configure64 --enable-freetype-config --disable-static --without-harfbuzz
%endif
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%if %{with bootstrap}
%configure32 --enable-freetype-config --disable-static --with-harfbuzz
%else
%configure32 --enable-freetype-config --disable-static --without-harfbuzz
%endif
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

find %{buildroot} -name '*.la' -delete
find %{buildroot} -name '*.a' -delete

%check
make -k check %{?_smp_mflags} |& tee %{_specdir}/%{name}-check-log || %{nocheck}

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_bindir}/freetype-config
%{_libdir}/*.so*
%{_datadir}/*

%files devel
%defattr(-,root,root)
%{_includedir}
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 2.13.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
