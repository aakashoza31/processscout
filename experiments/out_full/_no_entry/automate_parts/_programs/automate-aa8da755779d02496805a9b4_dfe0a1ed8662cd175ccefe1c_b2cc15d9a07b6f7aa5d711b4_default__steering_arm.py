import math

import sand3d as s3d


def steering_arm_alone():
    b0 = steering_arm_body()
    return s3d.assembly("steering_arm_alone", b0)


def steering_arm_body():
    return s3d.group(
        "steering_arm_body",
        s3d.transform(steering_arm("steering_arm"), x=0, y=0, z=191.77, rx=0, ry=0, rz=0),
    )


def steering_arm(
    name,
    length=1386.72,
    thickness=38.1,
    height=383.54,
    tab_width=127,
    web_top=68.58,
    tab_top=170.18,
    left_x=-377.35,
    right_x=359.33,
    crest_radius=104.14,
    crest_x=-336.71,
    crest_z=87.63,
    bore=25.4,
):
    bottom = -height / 2
    web_outline = s3d.poly(
        [
            (-length / 2, bottom),
            (length / 2, bottom),
            (length / 2, 0),
            (right_x - tab_width / 2, web_top),
            (-right_x + tab_width / 2, web_top),
            (-length / 2, -38.1),
        ]
    )
    web = s3d.extrude(name, web_outline, thickness / 2)
    web = s3d.at(web, rx=90)
    return add_tabs(
        web,
        thickness,
        tab_width,
        bottom,
        tab_top,
        left_x,
        right_x,
        crest_radius,
        crest_x,
        crest_z,
        bore,
    )


def add_tabs(web, t, w, bottom, top, lx, rx, r, cx, cz, bore):
    right = s3d.extrude("square_tab", s3d.rect(w, top - bottom), t / 2)
    right = s3d.at(right, x=rx, y=0, z=(top + bottom) / 2, rx=90)
    right = s3d.transform(right, y=t / 2)
    outline = s3d.poly(
        [
            (lx - w / 2, bottom),
            (lx + w / 2, bottom),
            (lx + w / 2, cz + r),
            (cx, cz + r),
            s3d.arc(center=(cx, cz), r=r, start=90, end=180),
            (lx - w / 2, bottom),
        ]
    )
    left = s3d.extrude("rounded_tab", outline, t / 2)
    left = s3d.hole(left, bore, on=(lx, top - t / 2))
    left = s3d.at(left, rx=90, y=t / 2)
    return s3d.join(web, left, right)
