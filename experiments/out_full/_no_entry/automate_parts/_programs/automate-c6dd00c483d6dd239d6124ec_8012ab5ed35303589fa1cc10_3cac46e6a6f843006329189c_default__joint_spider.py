import math

import sand3d as s3d


def joint_spider_alone():
    b0 = joint_spider_body()
    return s3d.assembly("joint_spider_alone", b0)


def joint_spider_body():
    return s3d.group(
        "joint_spider_body",
        s3d.transform(joint_spider("joint_spider"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def joint_spider(name, span=50.8, shaft_d=12.7, cross_d=9.53, cross_len=21.2, pitch=29.6):
    main = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), span, both=True), ry=90)
    cross = s3d.at(s3d.extrude("cross_shaft", s3d.circle(cross_d), cross_len, both=True), rx=90)
    copies = s3d.at(cross, on=s3d.grid(1, 2, 0, pitch))
    s3d.join(main, copies)
    return main
