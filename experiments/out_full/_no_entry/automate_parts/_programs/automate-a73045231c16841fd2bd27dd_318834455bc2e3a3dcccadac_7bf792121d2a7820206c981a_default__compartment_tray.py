import math

import sand3d as s3d


def compartment_tray_alone():
    b0 = compartment_tray_body()
    return s3d.assembly("compartment_tray_alone", b0)


def compartment_tray_body():
    return s3d.group(
        "compartment_tray_body",
        s3d.transform(compartment_tray("compartment_tray"), x=0, y=0, z=400, rx=0, ry=0, rz=0),
    )


def compartment_tray(name, length=2400, width=1000, height=800, wall=25, rim_angle=15):
    tray = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    tray = s3d.shell(tray, wall, open="top")
    tray = add_partitions(tray, length, width, height, wall)
    rim = s3d.Frame(
        (0, width / 2, height / 2),
        normal=(0, -math.sin(math.radians(rim_angle)), math.cos(math.radians(rim_angle))),
    )
    return s3d.split(tray, rim, keep="below")


def add_partitions(tray, length, width, height, wall):
    partition = s3d.extrude("partition", s3d.rect(wall, width - 2 * wall), height - wall)
    frames = s3d.grid(2, 1, length / 3, on=s3d.Frame((-wall / 2, 0, -height / 2 + wall)))
    return s3d.join(tray, s3d.at(partition, on=frames))
