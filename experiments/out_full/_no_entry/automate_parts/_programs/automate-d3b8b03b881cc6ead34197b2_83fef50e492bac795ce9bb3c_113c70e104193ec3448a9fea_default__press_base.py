import math

import sand3d as s3d


def press_base_alone():
    b0 = press_base_body()
    return s3d.assembly("press_base_alone", b0)


def press_base_body():
    return s3d.group(
        "press_base_body",
        s3d.transform(press_base("press_base"), x=0, y=0, z=11.93, rx=0, ry=0, rz=0),
    )


def press_base(
    name,
    length=75.98,
    width=20,
    height=23.86,
    rear_length=17.96,
    lip_radius=5,
    lip_axis_x=-32.99,
    lip_axis_z=4.06,
    peak_x=-30.2,
    wall=2.82,
    bore_d=3.5,
    bore_x=-28.4,
    bore_y=0.04,
    rear_height=11.86,
    rear_width=13.2,
    gap_root=4.88,
):
    end = length / 2
    peak = height / 2
    root = end - rear_length
    outline = s3d.poly(
        [
            (-end, lip_axis_z),
            s3d.arc(center=(lip_axis_x, lip_axis_z), r=lip_radius, start=180, end=125),
            (peak_x, peak),
            (end, rear_height / 2),
            (end, -rear_height / 2),
            (peak_x, -peak),
            (
                lip_axis_x + lip_radius * math.cos(math.radians(235)),
                -lip_axis_z + lip_radius * math.sin(math.radians(235)),
            ),
            s3d.arc(center=(lip_axis_x, -lip_axis_z), r=lip_radius, start=235, end=180),
            (-end, -lip_axis_z + wall / 5),
            (peak_x, -peak + wall),
            (root, -gap_root),
            (root, gap_root),
            (peak_x, peak - wall),
            (-end, lip_axis_z - wall / 5),
        ]
    )
    part = s3d.at(s3d.extrude(name, outline, width, both=True), rx=90)
    part = plan_taper(part, end, peak_x, width, rear_width, height)
    return jaw_bores(part, bore_d, bore_x, bore_y)


def plan_taper(part, end, peak_x, width, rear_width, height):
    plan = s3d.poly(
        [
            (-end, -width / 2),
            (peak_x, -width / 2),
            (end, -rear_width / 2),
            (end, rear_width / 2),
            (peak_x, width / 2),
            (-end, width / 2),
        ]
    )
    tool = s3d.extrude("plan", plan, height, both=True)
    return s3d.intersect(part, tool)


def jaw_bores(part, diameter, x, y):
    return s3d.hole(part, diameter, on=s3d.Frame((x, y, 0)))
