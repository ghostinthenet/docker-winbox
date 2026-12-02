# docker-winbox
Docker image for running MikroTik WinBox in ContainerLab.

## build.py
Retrieves the current version number of WinBox from MikroTik's download site and checks it against the image currently installed in Docker. If there is a newer version, it is retrieved, a new container image is built and tagged with "latest" and the current version number.

Usage:

<span style="font-family:monospace">[CT_USER=*user* CT_PASSWD=*password*] ./build.py</span>

The default CT_USER and CT_PASSWD values are "admin" but can be changed at build time based on your requirements.

Expected output:

```
$ ./build.py
Checking for new image...
[+] Building 2.9s (22/22) FINISHED
 => [internal] load local bake definitions                                                                                     0.0s
 => => reading from stdin 603B                                                                                                 0.0s
 => [internal] load build definition from Dockerfile                                                                           0.2s
 => => transferring dockerfile: 996B                                                                                           0.0s
 => [internal] load metadata for docker.io/library/debian:trixie-slim                                                          0.6s
 => [internal] load .dockerignore                                                                                              0.2s
 => => transferring context: 2B                                                                                                0.0s
 => [ 1/15] FROM docker.io/library/debian:trixie-slim@sha256:8aa5a7bf5a1955bddbe7d74fcdd0b91ab30e74362a8b73af672b0481b35b44a0  0.0s
 => [internal] load build context                                                                                              0.4s
 => => transferring context: 56.71MB                                                                                           0.2s
 => CACHED [ 2/15] COPY environment /etc/environment                                                                           0.0s
 => CACHED [ 3/15] COPY WinBox /home/admin/WinBox                                                                              0.0s
 => CACHED [ 4/15] COPY winbox.sh /home/admin/winbox.sh                                                                        0.0s
 => CACHED [ 5/15] COPY profile /home/admin/.profile                                                                           0.0s
 => CACHED [ 6/15] RUN apt update                                                                                              0.0s
 => CACHED [ 7/15] RUN apt install -y --no-install-recommends curl       dhcpcd       inetutils-ping       iproute2       lib  0.0s
 => CACHED [ 8/15] RUN apt clean                                                                                               0.0s
 => CACHED [ 9/15] RUN rm -rf /var/lib/apt/lists                                                                               0.0s
 => CACHED [10/15] RUN echo admin | passwd --stdin root                                                                        0.0s
 => CACHED [11/15] RUN useradd -m admin -k /etc/skel -s /bin/bash                                                              0.0s
 => CACHED [12/15] RUN echo admin | passwd --stdin admin                                                                       0.0s
 => CACHED [13/15] RUN mkdir -p /home/admin/.local/share/MikroTik/WinBox                                                       0.0s
 => CACHED [14/15] COPY settings.cfg.viw2 /home/admin/.local/share/MikroTik/WinBox/settings.cfg.viw2                           0.0s
 => CACHED [15/15] RUN chown -R admin:admin /home/admin                                                                        0.0s
 => exporting to image                                                                                                         0.2s
 => => exporting layers                                                                                                        0.0s
 => => writing image sha256:960b298f50415b46db10d982ec13db3fbc1cda7955dfc7e661d33321b240a25b                                   0.0s
 => => naming to docker.io/mikrotik/winbox:4.5                                                                                 0.1s
 => resolving provenance for metadata file                                                                                     0.0s
[+] build 1/1
 ✔ Image mikrotik/winbox:4.5 Built                                                                                             3.0s

$ docker image ls
REPOSITORY                   TAG              IMAGE ID       CREATED       SIZE
mikrotik/winbox              4.5              960b298f5041   4 days ago    603MB
mikrotik/winbox              latest           960b298f5041   4 days ago    603MB
```
## Using docker-winbox with ContainerLab and the official MikroTik CHR Docker image

Using the docker-winbox image is as simple as adding it to your lab's clab.yaml file:

```
topology:
  nodes:
    winbox:
      kind: linux
      image: mikrotik/winbox:latest
```

Once it has been added to the lab and deployed, WinBox can be run from any X11-enabled client using the following ssh command:

<span style="font-family:monospace">ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -X clab-*lab*-winbox -J *clab-server*</span>

SSH will connect to the winbox container for your lab via your ContainerLab server and will start a local copy of WinBox. The winbox container is connected to all lab CHR instances via the management network, so the local WinBox will be able to discover them via RoMON or let you connect to them by ContainerLab name.
