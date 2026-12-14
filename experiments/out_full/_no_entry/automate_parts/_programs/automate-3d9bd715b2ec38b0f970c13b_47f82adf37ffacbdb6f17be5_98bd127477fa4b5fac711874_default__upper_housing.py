import math

import sand3d as s3d


def upper_housing_alone():
    b0 = upper_housing_body()
    return s3d.assembly("upper_housing_alone", b0)


def upper_housing_body():
    return s3d.group(
        "upper_housing_body",
        s3d.transform(upper_housing("upper_housing"), x=0, y=0, z=57.61, rx=0, ry=0, rz=0),
    )


def upper_housing(
    name,
    w=40.64,
    d=24.57,
    h=115.22,
    axis_y=-9.99,
    panel_bottom=-10.62,
    panel_top=27.48,
    slot_w=1.78,
    slot_pitch=8.5,
):
    r = w / 2
    panel_r = r - 0.64
    outline = s3d.poly(
        [(-panel_r, axis_y), (-14.3, 4.3), (0, axis_y + panel_r), (14.3, 4.3), (panel_r, axis_y)]
    )
    panel = s3d.at(s3d.extrude(name, outline, panel_top - panel_bottom), z=panel_bottom)
    rear_slots(panel, slot_w, slot_pitch, axis_y, 5.25, panel_bottom, panel_top)
    # Meridional stations taken from the bell's turned silhouette.
    foot_profile = [
        (0, -h / 2),
        (19.05, -h / 2),
        s3d.spline(
            [
                (14, -51),
                (10.8, -43),
                (10.8, -34),
                (10.8, -28),
                (12, -23),
                (16, -17),
                (19.69, -13.16),
            ]
        ),
        (19.69, panel_bottom),
        (0, panel_bottom),
    ]
    # Crown: shoulder blend, tapered neck, annular groove and cap.
    crown_profile = [
        (0, panel_top),
        (r, panel_top),
        (19.69, 28.12),
        s3d.spline([(17, 29), (15, 31), (14.02, 33.06)]),
        (12.41, 37.48),
        s3d.spline([(10.4, 38), (10.2, 39.5), (11, 41), (13.7, 42)]),
        (14.31, 43.78),
        (14.31, 45.56),
        (11.67, 45.95),
        (9.335, 49.99),
        (0, 49.99),
    ]
    base = turned_end("base", foot_profile, axis_y)
    crown = turned_end("crown", crown_profile, axis_y)
    tab = mounting_tab(h, axis_y, 4.06, 3.3)
    return s3d.join(panel, base, crown, tab)


def rear_slots(ob, width, pitch, axis_y, end_y, bottom, top):
    tool = s3d.at(
        s3d.extrude("rear_slots", s3d.rect(width, 2 * (end_y - axis_y)), top - bottom),
        on=s3d.grid(3, 1, pitch),
        y=axis_y,
        z=bottom,
    )
    return s3d.cut(ob, tool)


def turned_end(name, profile, axis_y):
    return s3d.at(s3d.revolve(name, s3d.poly(profile), angle=180), y=axis_y)


def mounting_tab(h, axis_y, thickness, bore_d):
    frame = s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    profile = s3d.poly(
        [
            (axis_y - 4.25, 53.55),
            (axis_y - 4.25, h / 2),
            (axis_y + 0.4, h / 2),
            (axis_y + 5, 53),
            (axis_y + 5, 49.99),
            (axis_y + 0.4, 49.99),
        ]
    )
    tab = s3d.extrude("tab", profile, thickness, both=True, on=frame)
    s3d.hole(tab, bore_d, on=s3d.Frame((thickness / 2, -12.33, 55.7), normal=(1, 0, 0)))
    return tab
