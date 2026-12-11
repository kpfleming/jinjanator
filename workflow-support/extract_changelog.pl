#!/usr/bin/env perl

use strict;
use warnings;
use FindBin qw($Bin);

@ARGV == 1 && length $ARGV[0]
    or die "Usage: $0 VERSION\n";
my $version = $ARGV[0];
my $path = "$Bin/../CHANGELOG.md";
open my $changelog, '<', $path or die "Cannot open $path: $!\n";

my $found = 0;
while (my $line = <$changelog>) {
    if ($line =~ /^##\s/) {
        last if $found;
        $found = 1 if $line =~ /^## \[\Q$version\E\]\(/;
    }
    print $line if $found;
}

$found or die "Version '$version' not found in $path\n";
