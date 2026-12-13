%define _disable_ld_no_undefined	1

%define docver	1.4.3
%define oname	ZynAddSubFX

Name:		zynaddsubfx
Version:	3.0.6
Release:	2
Summary:	Real-time MIDI software synthesizer
Source0:	https://sourceforge.net/projects/zynaddsubfx/files/zynaddsubfx/%{version}/zynaddsubfx-%{version}.tar.bz2
# mxml 4 installs mxml4.pc and changed the load/save API. Upstream supports both.
Patch0:		zynaddsubfx-3.0.6-mxml4.patch
# Clang no longer sees uint8_t through an indirect include.
Patch1:		zynaddsubfx-3.0.6-stdint.patch
# FLTK 1.4 declares fl_open_display() in FL/platform.H.
Patch2:		zynaddsubfx-3.0.6-fltk14.patch
License:	GPLv2+
Group:		Sound
URL:		https://sourceforge.net/projects/zynaddsubfx/
BuildRequires:	libalsa-devel
BuildRequires:	fltk-devel
BuildRequires:	fltk-fluid
# fltk-config links the absolute libjpeg.so path. That symlink is in the devel package.
BuildRequires:	pkgconfig(libjpeg)
# fltk-config also links xkbcommon and dbus. fltk-devel does not require them.
BuildRequires:	pkgconfig(xkbcommon)
BuildRequires:	pkgconfig(dbus-1)
BuildRequires:	fftw3-devel
BuildRequires:	cmake
BuildRequires:	pkgconfig(jack)
BuildRequires:	pkgconfig(mxml4)
# libmxml4.so is a symlink. The devel package does not require the shared library.
BuildRequires:	%mklibname mxml 2
BuildRequires:	dssi-devel
BuildRequires:	pkgconfig(cairo)
BuildRequires:	pkgconfig(xpm)
BuildRequires:	pkgconfig(pixman-1)
BuildRequires:	ladspa-devel
BuildRequires:	pkgconfig(liblo)
BuildRequires:	doxygen
BuildRequires:	pkgconfig(bash-completion)
BuildRequires:	make

%description
A real-time software synthesizer for Linux with many features,
including polyphony, multi-timbral and microtonal capabilities.  It
includes randomness of some parameters,which makes warm sounds, like
analogue synthesizers. The program has system/insertion effects, too.

%package dssi
Summary:	DSSI synthesizer plugin
Group:		Sound
License:	GPLv2+
Requires:	%{name} = %{version}-%{release}

%description dssi
This is the DSSI synthesizer plugin of zynaddsubfx, which can be used
with DSSI hosts like qtractor, ghostess, rosegarden and others.


%prep
%autosetup -p1

chmod 644 *.txt

%build
%cmake -DPluginLibDir=%{_libdir}
%make_build

%install
%make_install -C build

%files
%doc AUTHORS.txt COPYING README.adoc
%{_bindir}/zynaddsubfx
%{_bindir}/zynaddsubfx-ext-gui
%{_datadir}/%{name}/examples/
%{_datadir}/%{name}/banks
%{_libdir}/lv2/Zyn*
%{_libdir}/vst/Zyn*
%{_datadir}/bash-completion/completions/zynaddsubfx
%{_datadir}/applications/*.desktop
%{_datadir}/pixmaps/%{name}.svg
%{_datadir}/pixmaps/zynaddsubfx.png

%files dssi
%{_libdir}/dssi/libzynaddsubfx_dssi.so
