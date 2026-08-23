Name:       ripgrep
Summary:    Line-oriented search tool similar to The Silver Searcher, ack and grep
Version:    15.2.0
Release:    1
Group:      Application/System
License:    MIT
URL:        https://github.com/direc85/ripgrep
Source0:    %{name}-%{version}.tar.xz
Source1:    vendor.tar.xz
Source2:    config.toml
BuildRequires:  rust
BuildRequires:  cargo
BuildRequires:  rust-std-static
BuildRequires:  curl

%description
ripgrep is a line-oriented search tool that recursively searches the current
directory for a regex pattern while respecting gitignore rules. ripgrep has
first class support on Windows, macOS and Linux.

%prep
%setup -q -n %{name}-%{version}/%{name}

# vendor.tar.xz
rm -f vendor
tar xf %SOURCE1

# .cargo/config.toml
mkdir -p .cargo
cp %SOURCE2 .cargo/

%build

# https://git.sailfishos.org/mer-core/gecko-dev/blob/master/rpm/xulrunner-qt5.spec#L224
# When cross-compiling under SB2 rust needs to know what arch to emit
# when nothing is specified on the command line. That usually defaults
# to "whatever rust was built as" but in SB2 rust is accelerated and
# would produce x86 so this is how it knows differently. Not needed
# for native x86 builds
%ifarch %arm
export SB2_RUST_TARGET_TRIPLE=armv7-unknown-linux-gnueabihf
export CFLAGS_armv7_unknown_linux_gnueabihf=$CFLAGS
export CXXFLAGS_armv7_unknown_linux_gnueabihf=$CXXFLAGS
%endif
%ifarch aarch64
export SB2_RUST_TARGET_TRIPLE=aarch64-unknown-linux-gnu
export CFLAGS_aarch64_unknown_linux_gnu=$CFLAGS
export CXXFLAGS_aarch64_unknown_linux_gnu=$CXXFLAGS
%endif
%ifarch %ix86
export SB2_RUST_TARGET_TRIPLE=i686-unknown-linux-gnu
export CFLAGS_i686_unknown_linux_gnu=$CFLAGS
export CXXFLAGS_i686_unknown_linux_gnu=$CXXFLAGS
%endif

export CFLAGS="-O2 -g -pipe -Wall -Wp,-D_FORTIFY_SOURCE=2 -fexceptions -fstack-protector --param=ssp-buffer-size=4 -Wformat -Wformat-security -fmessage-length=0"
export CXXFLAGS=$CFLAGS

%ifnarch %ix86
export HOST_CC=host-cc
export HOST_CXX=host-cxx
export CC_i686_unknown_linux_gnu=$HOST_CC
export CXX_i686_unknown_linux_gnu=$HOST_CXX
%endif

# Set meego cross compilers
export PATH=/opt/cross/bin/:$PATH
export CARGO_TARGET_ARMV7_UNKNOWN_LINUX_GNUEABIHF_LINKER=armv7hl-meego-linux-gnueabi-gcc
export CC_armv7_unknown_linux_gnueabihf=armv7hl-meego-linux-gnueabi-gcc
export CXX_armv7_unknown_linux_gnueabihf=armv7hl-meego-linux-gnueabi-g++
export AR_armv7_unknown_linux_gnueabihf=armv7hl-meego-linux-gnueabi-ar
export CARGO_TARGET_AARCH64_UNKNOWN_LINUX_GNU_LINKER=aarch64-meego-linux-gnu-gcc
export CC_aarch64_unknown_linux_gnu=aarch64-meego-linux-gnu-gcc
export CXX_aarch64_unknown_linux_gnu=aarch64-meego-linux-gnu-g++
export AR_aarch64_unknown_linux_gnu=aarch64-meego-linux-gnu-ar

cargo build \
  -j 1 \
  --verbose \
  --release \
  --features=pcre2 \
  --target=$SB2_RUST_TARGET_TRIPLE

%install

%ifarch %arm
SB2_RUST_TARGET_TRIPLE=armv7-unknown-linux-gnueabihf
%endif
%ifarch aarch64
SB2_RUST_TARGET_TRIPLE=aarch64-unknown-linux-gnu
%endif
%ifarch %ix86
SB2_RUST_TARGET_TRIPLE=i686-unknown-linux-gnu
%endif

install -D target/$SB2_RUST_TARGET_TRIPLE/release/rg %{buildroot}%{_bindir}/rg

%files
%{_bindir}/*

%changelog

* Sun Aug 23 2026 Matti Viljanen <matti.viljanen@kapsi.fi> - 15.2.0
- Update to 15.2.0

* Mon Sep 15 2025 Matti Viljanen <matti.viljanen@kapsi.fi> - 14.1.1-1
- Initial Chum release
