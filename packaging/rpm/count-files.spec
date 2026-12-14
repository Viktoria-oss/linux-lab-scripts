Name:           count-files
Version:        2.0
Release:        %{?build_number}%{!?build_number:1}%{?dist}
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
mkdir -p %{buildroot}%{_mandir}/man1
mkdir -p %{buildroot}%{_sysconfdir}
install -m 755 count_files.sh %{buildroot}%{_bindir}/count_files
install -m 644 count_files.1 %{buildroot}%{_mandir}/man1/count_files.1
install -m 644 count_files.conf %{buildroot}%{_sysconfdir}/count_files.conf

%pre
if [ $1 -eq 1 ]; then
    echo "count-files: installing..."
else
    echo "count-files: upgrading..."
fi

%post
mkdir -p /var/log/count-files
echo "$(date) count-files %{version} installed" >> /var/log/count-files/install.log
echo "count-files %{version} is ready. Config: /etc/count_files.conf"

%postun
if [ $1 -eq 0 ]; then
    rm -rf /var/log/count-files
fi

%files
%{_bindir}/count_files
%{_mandir}/man1/count_files.1*
%config(noreplace) %{_sysconfdir}/count_files.conf

%changelog
* Wed Dec 09 2026 Viktoriia Podterhera <vikapodtergera@gmail.com> - 2.0-1
- Add man page, configuration file and --help/--version options
- Add %%pre, %%post and %%postun scriptlets
* Mon Dec 07 2026 Viktoriia Podterhera <vikapodtergera@gmail.com> - 1.0-1
- Initial package release
