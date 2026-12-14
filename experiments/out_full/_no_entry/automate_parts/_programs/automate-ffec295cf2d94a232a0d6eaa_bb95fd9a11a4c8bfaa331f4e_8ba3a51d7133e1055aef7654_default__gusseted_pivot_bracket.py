import math

import sand3d as s3d


def gusseted_pivot_bracket_alone():
    b0 = gusseted_pivot_bracket_body()
    return s3d.assembly("gusseted_pivot_bracket_alone", b0)


def gusseted_pivot_bracket_body():
    return s3d.group(
        "gusseted_pivot_bracket_body",
        s3d.transform(
            gusseted_pivot_bracket("gusseted_pivot_bracket"), x=0, y=0, z=32.5, rx=0, ry=0, rz=0
        ),
    )


def gusseted_pivot_bracket(
    name, width=20, depth=20, height=65, bore_d=7, plate_t=7, gusset_top=12.35, foot_t=5
):
    bottom = -height / 2
    pivot_z = height / 2 - width / 2
    outline = s3d.poly(
        [
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, pivot_z),
            s3d.arc(center=(0, pivot_z), r=width / 2, start=0, end=180),
        ]
    )
    bracket = s3d.extrude(name, outline, plate_t, both=True)
    bracket = s3d.at(bracket, rx=90)
    bracket = pivot_bore(bracket, bore_d, pivot_z)
    bracket = add_gusset(bracket, width, depth, bottom, gusset_top, foot_t, plate_t)
    return bracket


def pivot_bore(bracket, diameter, pivot_z):
    return s3d.hole(bracket, diameter, on=s3d.Frame((0, 0, pivot_z), normal=(0, 1, 0)))


def add_gusset(bracket, width, depth, bottom, top, foot_t, plate_t):
    outline = s3d.poly(
        [
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, bottom + foot_t),
            (-width / 2 + plate_t / 2, top),
            (-width / 2, top),
        ]
    )
    gusset = s3d.at(s3d.extrude("gusset", outline, depth, both=True), rx=90)
    return s3d.join(bracket, gusset)
