import math

import sand3d as s3d


def spinner_cap_bottom_alone():
    b0 = spinner_cap_bottom_body()
    return s3d.assembly("spinner_cap_bottom_alone", b0)


def spinner_cap_bottom_body():
    return s3d.group(
        "spinner_cap_bottom_body",
        s3d.transform(spinner_cap_bottom("spinner_cap_bottom"), x=0, y=0, z=2.98, rx=0, ry=0, rz=0),
    )


def spinner_cap_bottom(
    name,
    diameter=59.4,
    thickness=5.96,
    pin_diameter=11.6,
    rim_chamfer=1,
    underside_diameter=54.03,
    recess_diameter=32,
    recess_fillet=2,
    recess_floor=-0.48,
    rim_top=0.57,
    boss_top_diameter=7.2,
    boss_shoulder_diameter=8.37,
    boss_base_diameter=9.07,
    boss_shoulder_z=2.48,
):
    radius = diameter / 2
    bottom = -thickness / 2
    top = thickness / 2
    rim_low = rim_top - rim_chamfer * 2
    recess_radius = recess_diameter / 2
    profile = s3d.poly(
        [
            (0, bottom),
            (underside_diameter / 2, bottom),
            (radius, rim_low),
            (radius, rim_top - rim_chamfer),
            (radius - rim_chamfer, rim_top),
            (recess_radius, rim_top),
            s3d.arc(
                center=(recess_radius, rim_top - recess_fillet), r=recess_fillet, start=90, end=150
            ),
            (recess_radius - recess_fillet, recess_floor),
            (pin_diameter / 2, recess_floor),
            (pin_diameter / 2, recess_floor + rim_chamfer),
            (boss_base_diameter / 2, recess_floor + rim_chamfer),
            (boss_shoulder_diameter / 2, boss_shoulder_z),
            (boss_top_diameter / 2, top),
            (0, top),
        ]
    )
    return s3d.revolve(name, profile)
