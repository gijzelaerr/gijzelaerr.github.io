---
title: "KERN-3 has been released"
date: 2017-12-18 11:46:05 +0000
description: "A new release of KERN, the set of radio astronomy packages for Ubuntu LTS."
tags: [Radio astronomy, KERN]
image: /images/writing/kern-3-has-been-released/1.jpg
original_name: Medium
original_url: https://medium.com/@gijzelaerr/kern-3-has-been-released-a6ff0f92fb12
---

<figure>
    <img src="/images/writing/kern-3-has-been-released/1.jpg" alt="MeerKAT radio telescope dishes in South Africa" loading="lazy">
    <figcaption>The MeerKAT array in South Africa</figcaption>
</figure>

It happened already a couple of weeks ago, but the SKA South Africa team has made a new KERN release. KERN is a bi-annually released set of radio astronomy packages, targeted at the Ubuntu LTS platform. These packages are used to analyse and process data coming out of radio telescopes like [MeerKAT](http://www.ska.ac.za/gallery/meerkat/) and [LOFAR](http://www.lofar.org/). We bundle a fixed set of these tools together so it becomes easier to set up a consistent and tidy data reduction environment. Next to the packages we supply tooling for easy creation of containers for for example Docker and Singularity.

<figure>
    <img src="/images/writing/kern-3-has-been-released/2.png" alt="Radio image of a galaxy with two bright lobes and a dot in the centre" loading="lazy">
    <figcaption>Part of the MeerKAT First Light image. This image shows a “Fanaroff-Riley Class 2” (FR2) object: a massive black hole in the distant universe (matter falling into it produces the bright dot at the center) launching jets of powerful electrons moving at close to the speed of light that emit radio waves detected with MeerKAT’s sharp view of the radio sky (thin lines connecting the central dot to the brighter lobes of radio emission).</figcaption>
</figure>

If you have Ubuntu 16.04 installed you can directly start using KERN-3 by enabling the repository:

    $ sudo apt-get install software-properties-common
    $ sudo add-apt-repository -s ppa:kernsuite/kern-3
    $ sudo apt-add-repository multiverse

Now you can install any package that is bundled with KERN, for example the WSClean package:

    $ sudo apt-get install wsclean

You can also use KERN-3 very easily in combination with Docker or Singularity. We have prepared a KERN base image for you that has the repository already enabled, and comes bundles with an easy to use `docker-apt-install` command. This command solves various issues using apt in combination with Docker, for example it makes sure the Docker image size minimal. See an example below:

    FROM kernsuite/base:3
    RUN docker-apt-install wsclean

This will create a clean Docker image with only WSClean installed, while making sure no caches are stored, making the image unnecessary big. If you have created the Docker image you can also pull it in into Singularity. This is actually quite flexible, you can prepare your data reduction pipeline or simulation on your local machine, make a docker image, push that to Docker hub and then pull it in at your local HPC provider to run it inside a Singularity container.

All packages in KERN have been updated to their latest version. See a full list of the current packages and their versions at the bottom of this post. As always, when you experience any problems related to the packages please open a bug report at the issue tracker of the KERN packages Github page:

[kernsuite/packaging](https://github.com/kernsuite/packaging)

We can only solve a problem if we know about the problem! Note that KERN is maintained by a tiny team, so extra brownie points for a bug report that also contains a solution ;)

- 21cmfast (1.3–1kern1)
- aips (31dec16–1kern1)
- aoflagger (2.9.0–1kern2)
- casacore (2.4.0–1kern1)
- casacore-data (20171218–000001–1)
- casalite (5.1.1–1kern2)
- casarest (1.4.2–1ubuntu1)
- casasynthesis (0.1–1kern5)
- cassbeam (1.1–1kern2)
- chgcentre (1.5–1kern1)
- cub (1.7.4–1kern1)
- cubical (0.9.2.1–1)
- drive-casa (0.7.6–1)
- dspsr (0+git20171107–1kern1)
- dysco (1.0.1–1kern2)
- factor (1.3–1)
- galsim (1.5.0–1kern2)
- karma (1.7.25–1kern2)
- katdal (0.8–1kern1)
- katpoint (0.7–1kern1)
- katversion (0.7–1kern1)
- kittens (1.3.3–1kern5)
- lofar (3.0.3–1kern1)
- losoto (1.0.1–1kern1)
- lsmtool (1.2.0–1)
- makems (1.3.0–1kern3)
- meqtrees-cattery (1.5.1–1kern1)
- meqtrees-timba (1.5.0–1kern4)
- montblanc (0.4.0-alpha3–1kern1)
- msutils (0.0.2–1kern3)
- multinest (2.14+git20150803–1kern1)
- obit (22JUN10l-1kern1)
- oskar (2.6.1–1kern4)
- owlcat (1.4.2–1kern1)
- parseltongue (2.3–1ubuntu1ppa1~trusty1kern1)
- prefactor (2.0.2–1kern2)
- presto (2+git20171031–1kern5)
- psrcat (1.57–1)
- psrchive (2012.12+20171106–1kern1)
- purify (2.0.0–1kern3)
- purr (1.3.1–1kern3)
- pymoresane (0.3.6–1kern3)
- python-casacore (2.2.1–1)
- pyvo (0.5.0+dfsg-1kern3)
- pyxis (1.5.1–1kern1)
- rfimasker (1.0–1kern1)
- rmextract (0.1–1kern1)
- rpfits (2.24–1kern1)
- sagecal (0.2+20171103–1kern1)
- scatterbrane (0.0+git20160122–1kern2)
- sigproc (0.0+git20161025–1kern1)
- sigpyproc (0.0+git20160115–1kern1)
- simfast21 (2.0~beta-1kern1)
- simms (0.9.7–1kern1)
- singularity-container (2.4–1kern1)
- sopt (2.0.0–2kern1)
- sourcery (1.2.6–1kern2)
- spdlog (1:0.11.0–2kern2)
- stimela (0.3.0–1kern1)
- tempo (0+git20171027–1kern1)
- tempo2 (2017.03.1–1kern2)
- tigger (1.3.10–1kern1)
- tirific (2.3.8–1kern1)
- tkp (4.0–1kern1)
- tmv (0.74–1kern2)
- transitions (0.6.3–1)
- wsclean (2.5–1kern1)

Enjoy!
