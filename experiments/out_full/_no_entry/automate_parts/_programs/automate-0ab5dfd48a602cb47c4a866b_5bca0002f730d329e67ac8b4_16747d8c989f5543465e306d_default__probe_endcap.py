import math

import sand3d as s3d


def probe_endcap_alone():
    b0 = probe_endcap_body()
    return s3d.assembly("probe_endcap_alone", b0)


def probe_endcap_body():
    return s3d.group(
        "probe_endcap_body",
        s3d.transform(probe_endcap("probe_endcap"), x=0, y=0, z=3.25, rx=0, ry=0, rz=0),
    )


def probe_endcap(name, d=6, h=6.5, bore=5):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(body, bore, depth=h - 1)
    s3d.hole(
        body,
        1.25,
        on=[(1.5, 0, -2.75), (-1.5, 0, -2.75), (0, -1.5, -2.75), (0, 1.5, -2.75)],
        depth=1,
    )
    s3d.hole(body, 0.5, on=(0, 0, -2.85), depth=0.8)
    return body
