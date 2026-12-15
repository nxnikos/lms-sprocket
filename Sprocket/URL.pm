# Copyright (c) 2019 Alex Harper
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are
# met:
#
#     (1) Redistributions of source code must retain the above copyright
#     notice, this list of conditions and the following disclaimer.
#
#     (2) Redistributions in binary form must reproduce the above copyright
#     notice, this list of conditions and the following disclaimer in
#     the documentation and/or other materials provided with the
#     distribution.
#
#     (3)The name of the author may not be used to
#     endorse or promote products derived from this software without
#     specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE AUTHOR ``AS IS'' AND ANY EXPRESS OR
# IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
# WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY DIRECT,
# INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
# (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION)
# HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT,
# STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING
# IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.

package Plugins::Sprocket::URL;

use strict;
use warnings;

use Slim::Utils::Log;
use Slim::Web::ImageProxy;

my $log = logger('plugin.sprocket');

sub IsOurURL {
	my ($url) = @_;
	if ($url =~ /^sprocket:/) {
		return 1;
	} else {
		return 0;
	}
}

sub HandlerURLForEpisode {
	my ($episode) = @_;

	if ($episode->{'uuid'}) {
		return "sprocket://episode/" . $episode->{'uuid'};
	} else {
		return undef();
	}
}

sub EpisodeUUIDFromHandlerURL {
	my ($url) = @_;

	if ($url =~ /^sprocket:\/\/episode\/(\S+)$/) {
		return $1;
	} else {
		return undef();
	}
}

sub ProxiedImageURL {
	my ($url) = @_;
	if ($url) {
		return Slim::Web::ImageProxy::proxiedImage($url);
	} else {
		return undef();
	}
}

1;
