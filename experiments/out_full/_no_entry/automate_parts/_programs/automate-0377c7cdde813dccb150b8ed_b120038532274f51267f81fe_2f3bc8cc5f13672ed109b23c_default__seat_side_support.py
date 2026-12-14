import math

import sand3d as s3d


def seat_side_support_alone():
    b0 = seat_side_support_body()
    return s3d.assembly("seat_side_support_alone", b0)


def seat_side_support_body():
    return s3d.group(
        "seat_side_support_body",
        s3d.transform(seat_side_support("seat_side_support"), x=0, y=0, z=71.23, rx=0, ry=0, rz=0),
    )


def seat_side_support(
    name,
    thickness=5,
    length=494.05,
    height=142.47,
    foot_z=-69.74,
    ledge_z=-29.15,
    tab_z=45.36,
    tab_y=-224.36,
    crown_y=-103.19,
    crown_z=36.24,
    nose_y=182.03,
    nose_z=-36.76,
    crown_r=35,
    nose_r=65,
):
    end_y = length / 2
    slope = 82
    a = math.radians(slope)
    crown_top = (crown_y + crown_r * math.cos(a), crown_z + crown_r * math.sin(a))
    nose_top = (nose_y + nose_r * math.cos(a), nose_z + nose_r * math.sin(a))
    outline = s3d.poly(
        [
            (tab_y - 15, foot_z),
            (end_y, foot_z),
            (end_y, nose_z),
            s3d.arc(center=(nose_y, nose_z), r=nose_r, start=0, end=slope),
            crown_top,
            s3d.arc(center=(crown_y, crown_z), r=crown_r, start=slope, end=150),
            (-178, -23),
            s3d.tangent_arc((-188, ledge_z)),
            (tab_y + 30, ledge_z),
            s3d.tangent_arc((tab_y + 20, ledge_z + 10)),
            (tab_y + 20, tab_z),
            (tab_y - 20, tab_z),
            (tab_y - 20, ledge_z),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = support_windows(plate, ledge_z)
    s3d.hole(plate, 12, on=(tab_y, tab_z - 20))
    return s3d.at(plate, rx=90, rz=90)


def support_windows(plate, bottom):
    small = s3d.poly(
        [
            (-120, 43),
            (-77, 37),
            s3d.tangent_arc((-61, 18)),
            (-61, bottom + 20),
            s3d.tangent_arc((-81, bottom)),
            (-139, bottom),
            s3d.tangent_arc((-148, -14)),
        ]
    )
    large = s3d.poly(
        [
            (-16, 27),
            (186, 0),
            s3d.tangent_arc((210, -15)),
            s3d.tangent_arc((200, bottom)),
            (-16, bottom),
            s3d.tangent_arc((-36, bottom + 20)),
            (-36, 7),
            s3d.tangent_arc((-16, 27)),
        ]
    )
    s3d.pocket(plate, small)
    s3d.pocket(plate, large)
    return plate
