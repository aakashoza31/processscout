import math

import sand3d as s3d


def support_housing_alone():
    b0 = support_housing_body()
    return s3d.assembly("support_housing_alone", b0)


def support_housing_body():
    return s3d.group(
        "support_housing_body",
        s3d.transform(support_housing("support_housing"), x=0, y=0, z=51.12, rx=0, ry=0, rz=0),
    )


def support_housing(name, w=73.53, d=66.75, h=102.23, end_r=5.08, edge_r=3.175, shoulder_r=6.35):
    body = housing_outline(name, w, d, h, edge_r, shoulder_r)
    s3d.fillet(body, end_r, edges="top bottom")
    body = s3d.at(body, rx=90, rz=90)
    s3d.hole(body, 2.29, on=s3d.Frame((0, -6.58, 0.67), normal=(1, 0, 0)))
    return body


def housing_outline(name, w, d, h, r, relief_r):
    back = -d / 2
    front = d / 2
    low = -h / 2
    top_step = 35.8
    lower_step = -38.05
    upper_c = 27.59
    lower_c = 27.12
    upper_lip = 18.07
    lower_lip = 17.6
    profile = s3d.poly(
        [
            (back, low + r),
            (back, 47.06),
            s3d.arc(center=(back + r, 47.06), r=r, start=180, end=90),
            (upper_lip, 47.89 + r),
            s3d.arc(center=(upper_lip, 47.89), r=r, start=90, end=0),
            (upper_c - relief_r, top_step + relief_r),
            s3d.arc(center=(upper_c, top_step + relief_r), r=relief_r, start=180, end=270),
            (front - r, top_step),
            s3d.arc(center=(front - r, top_step - r), r=r, start=90, end=0),
            (front, lower_step + r),
            s3d.arc(center=(front - r, lower_step + r), r=r, start=0, end=-90),
            (lower_c, lower_step),
            s3d.arc(center=(lower_c, lower_step - relief_r), r=relief_r, start=90, end=180),
            (lower_lip + r, low + r),
            s3d.arc(center=(lower_lip, low + r), r=r, start=0, end=-90),
            (back + r, low),
            s3d.arc(center=(back + r, low + r), r=r, start=270, end=180),
        ]
    )
    return s3d.extrude(name, profile, w, both=True)
