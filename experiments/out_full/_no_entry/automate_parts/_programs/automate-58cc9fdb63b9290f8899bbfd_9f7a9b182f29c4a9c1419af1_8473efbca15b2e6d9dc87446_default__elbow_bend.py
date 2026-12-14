import math

import sand3d as s3d


def elbow_bend_alone():
    b0 = elbow_bend_body()
    return s3d.assembly("elbow_bend_alone", b0)


def elbow_bend_body():
    return s3d.group(
        "elbow_bend_body",
        s3d.transform(elbow_bend("elbow_bend"), x=0, y=0, z=21.48, rx=0, ry=0, rz=0),
    )


def elbow_bend(name, width=28.58, reach=42.96, bend_d=50.8, bore_d=25.4):
    elbow = quarter_tube(name, bend_d / 2, width, bore_d)
    return s3d.at(elbow, rx=90, rz=270, y=reach / 2, z=-reach / 2)


def quarter_tube(name, radius, diameter, bore):
    profile = s3d.poly([s3d.arc(center=(radius, 0), r=diameter / 2)])
    outside = s3d.revolve(name, profile, angle=90)
    return s3d.shell(outside, (diameter - bore) / 2, open="start end")
