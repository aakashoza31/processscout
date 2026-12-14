import math

import sand3d as s3d


def spinner_button_alone():
    b0 = spinner_button_body()
    return s3d.assembly("spinner_button_alone", b0)


def spinner_button_body():
    return s3d.group(
        "spinner_button_body",
        s3d.transform(spinner_button("spinner_button"), x=0, y=0, z=3, rx=0, ry=0, rz=0),
    )


def spinner_button(
    name,
    diameter=35,
    thickness=3,
    hub_d=12,
    hub_top=3,
    recess_d=32.5,
    recess_depth=1,
    land_d=19,
    land_h=0.2,
    rim_r=0.5,
    bevel_angle=20,
):
    plate = s3d.at(s3d.cylinder(name, diameter, thickness), z=-thickness)
    s3d.fillet(plate, rim_r, edges="bottom")
    recess(plate, recess_d, recess_depth)
    land = s3d.at(s3d.cylinder("land", land_d, land_h), z=-recess_depth)
    bevel_h = recess_depth
    hub = s3d.at(
        s3d.cylinder("hub", hub_d, hub_top - bevel_h + recess_depth - land_h),
        z=-recess_depth + land_h,
    )
    cap = s3d.at(
        s3d.cone(
            "cap", hub_d, bevel_h, d2=hub_d - 2 * bevel_h * math.tan(math.radians(bevel_angle))
        ),
        z=hub_top - bevel_h,
    )
    return s3d.join(plate, land, hub, cap)


def recess(ob, diameter, depth):
    return s3d.hole(ob, diameter, on=ob.face("top"), depth=depth)
