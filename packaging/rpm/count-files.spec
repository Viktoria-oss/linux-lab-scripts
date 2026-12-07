Name:           count-files
Version:        1.0
Release:        1%{?dist}
Summary:        Script to count files in a directory
 
License:        MIT
URL:            https://github.com/Viktoria-oss/linux-lab-scripts
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch
Requires:       bash
Requires:       coreutils
Requires:       findutils
Requires:       gawk
 
%description
A Bash script that counts files, directories and symbolic links
in a given directory (default /etc), with optional filtering by
extension, recursive mode and total size calculation.
 
%prep
%setup -q
 
%install
mkdir -p %{buildroot}%{_bindir}
install -m 755 count_files.sh %{buildroot}%{_bindir}/count_files
 
%files
%{_bindir}/count_files
 
%changelog
* Tue Dec 7 2026 Viktoriia Podterhera <vikapodtergera@gmail.com> - 1.0-1
- Initial package release

