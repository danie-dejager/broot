%define name broot
%define version 1.63.0
%define release 1%{?dist}

Summary:  Fast cd command that learns your habits
Name:     %{name}
Version:  %{version}
Release:  %{release}
License:  MIT
URL:      https://github.com/Canop/broot
Source0:  https://github.com/Canop/broot/archive/refs/tags/v%{version}.tar.gz

%define debug_package %{nil}
%undefine _package_note_file

BuildRequires: gcc
BuildRequires: make
BuildRequires: gzip
BuildRequires: upx

%if 0%{?fedora}
BuildRequires: rust
BuildRequires: cargo
%else
BuildRequires: curl
%endif

%description
broot is a blazing fast alternative to cd, inspired by z and z.lua. It keeps
track of the directories you use most frequently, and uses a ranking algorithm
to navigate to the best match.

%prep
%setup -q

%build
%if 0%{?fedora}
cargo build --release
%else
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
export PATH="$PATH:$HOME/.cargo/bin"
cargo build --release
%endif


strip --strip-all target/release/%{name}
upx target/release/%{name}

%install
mkdir -p %{buildroot}%{_bindir}
install -m 755 target/release/%{name} %{buildroot}%{_bindir}

%files
%license LICENSE
%doc README.md CHANGELOG.md
%{_bindir}/%{name}

%changelog
* Sun Dec 13 2026 - Danie de Jager - 1.63.0-1
* Fri Dec 11 2026 - Danie de Jager - 1.62.0-1
* Sat Oct 03 2026 - Danie de Jager - 1.61.0-1
* Sun Sep 27 2026 - Danie de Jager - 1.60.2-1
* Wed Sep 09 2026 - Danie de Jager - 1.60.1-1
* Mon Sep 07 2026 - Danie de Jager - 1.60.0-1
* Sun Aug 23 2026 - Danie de Jager - 1.59.0-1
* Mon Jul 13 2026 - Danie de Jager - 1.58.0-1 
* Tue Jun 2 2026 - Danie de Jager - 1.57.0-1 
* Fri May 15 2026 - Danie de Jager - 1.56.4-1
* Fri Mar 27 2026 - Danie de Jager - 1.56.2-1
* Fri Mar 20 2026 - Danie de Jager - 1.56.1-1
* Mon Jan 09 2026 - Danie de Jager - 1.55.0-1
* Thu Jan 15 2026 - Danie de Jager - 1.54.0-2
* Thu Dec 4 2025 - Danie de Jager - 1.54.0-1
* Sun Nov 9 2025 - Danie de Jager - 1.53.0-1
* Sat Nov 1 2025 - Danie de Jager - 1.52.0-1
* Mon Oct 20 2025 - Danie de Jager - 1.51.1-2
* Sun Oct 5 2025 - Danie de Jager - 1.50.1-1
* Fri Sep 26 2025 - Danie de Jager - 1.50.0-1
* Mon Sep 15 2025 - Danie de Jager - 1.49.1-1
* Sat Sep 13 2025 - Danie de Jager - 1.49.0-1
* Fri Aug 29 2025 - Danie de Jager - 1.48.0-1
* Tue Jul 1 2025 - Danie de Jager - 1.47.0-1
* Wed Jun 4 2025 - Danie de Jager - 1.46.5-1
* Wed May 14 2025 - Danie de Jager - 1.46.4-1
* Wed Apr 25 2025 - Danie de Jager - 1.46.3-1
* Wed Apr 23 2025 - Danie de Jager - 1.46.2-1
* Wed Apr 16 2025 - Danie de Jager - 1.46.0-1
* Sun Apr 6 2025 - Danie de Jager - 1.45.1-1
- Switched to using system Rust toolchain for al2023.
* Thu Feb 13 2025 - Danie de Jager - 1.44.7-1
* Thu Feb 6 2025 - Danie de Jager - 1.44.6-2
- Rebuilt with rustc 1.84.1
* Sun Jan 12 2025 - Danie de Jager - 1.44.6-1
* Fri Jan 3 2025 - Danie de Jager - 1.44.5-1
* Sat Dec 28 2024 - Danie de Jager - 1.44.3-1
* Fri Dec 20 2024 - Danie de Jager - 1.44.2-2
* Thu Oct 17 2024 - Danie de Jager - 1.44.1-1
* Thu Sep 12 2024 - Danie de Jager - 1.44.0-1
* Sun Aug 25 2024 - Danie de Jager - 1.43.0-1
* Sun Aug 25 2024 - Danie de Jager - 1.42.0-1
* Mon Aug 5 2024 Danie de Jager - 1.41.1-1 
* Wed Jul 17 2024 Danie de Jager - 1.40.0-1 
* Mon Jul 8 2024 Danie de Jager - 1.39.2-1 
* Sun Jul 7 2024 Danie de Jager - 1.39.1-1 
* Sat Jun 1 2024 Danie de Jager - 1.39.0-1 
* Mon May 6 2024 Danie de Jager - 1.38.0-1 
* Mon Apr 29 2024 Danie de Jager - 1.37.0-1 
* Fri Apr 26 2024 Danie de Jager - 1.36.1-2
- Built with rustc 1.77.2
* Mon Mar 11 2024 Danie de Jager - 1.36.1-1
* Wed Mar 8 2024 Danie de Jager - 1.35.0-1
* Wed Feb 21 2024 Danie de Jager - 1.34.0-1
- Initial RPM build
