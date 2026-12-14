import math

import sand3d as s3d


def base_disk_alone():
    b0 = base_disk_body()
    return s3d.assembly("base_disk_alone", b0)


def base_disk_body():
    return s3d.group(
        "base_disk_body",
        s3d.transform(base_disk("base_disk"), x=0, y=0, z=60, rx=0, ry=0, rz=0),
    )


def base_disk(
    name, diameter=120, thickness=6, bore=2.5, slot_width=20, slot_height=6, slot_z=31, recess=1
):
    disk = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(disk, bore)
    slot = s3d.at(
        s3d.box("recess", slot_width, slot_height, recess), y=slot_z, z=thickness / 2 - recess / 2
    )
    s3d.cut(disk, slot)
    return s3d.at(disk, rx=90)
