import math

import sand3d as s3d


def machine_screw_alone():
    b0 = machine_screw_body()
    return s3d.assembly("machine_screw_alone", b0)


def machine_screw_body():
    return s3d.group(
        "machine_screw_body",
        s3d.transform(machine_screw("machine_screw"), x=0, y=0, z=27.72, rx=0, ry=0, rz=0),
    )


def machine_screw(
    name,
    shaft_d=4.63,
    major_d=6.35,
    shaft_l=46.22,
    head_d=16.81,
    sphere_d=21.16,
    neck_w=6.6,
    neck_h=4.49,
    pitch=1.27,
):
    shaft_top = 19.31
    shaft_bottom = shaft_top - shaft_l
    core = s3d.at(s3d.cylinder("core", shaft_d, shaft_l), z=shaft_bottom)
    threaded = s3d.at(s3d.thread(name, major_d, shaft_l, pitch), z=shaft_bottom)
    neck = s3d.at(s3d.box("neck", neck_w, neck_w, neck_h), z=shaft_top)
    cap = spherical_cap(head_d, sphere_d, 16.9, shaft_top + neck_h, 0.37)
    return s3d.join(threaded, core, neck, cap)


def spherical_cap(diameter, sphere_d, center_z, base_z, edge_r):
    cap = s3d.at(s3d.sphere("head", sphere_d), z=center_z - sphere_d / 2)
    clip = s3d.at(s3d.box("cap_limit", diameter, diameter, sphere_d / 2), z=base_z)
    cap = s3d.intersect(cap, clip)
    return s3d.fillet(cap, edge_r, edges="bottom")
