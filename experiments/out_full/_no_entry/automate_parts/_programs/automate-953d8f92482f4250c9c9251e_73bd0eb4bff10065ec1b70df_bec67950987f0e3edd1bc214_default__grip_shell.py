import math

import sand3d as s3d


def grip_shell_alone():
    b0 = grip_shell_body()
    return s3d.assembly("grip_shell_alone", b0)


def grip_shell_body():
    return s3d.group(
        "grip_shell_body",
        s3d.transform(grip_shell("grip_shell"), x=0, y=0, z=50.38, rx=0, ry=0, rz=0),
    )


def grip_shell(
    name,
    width=39.51,
    length=200,
    height=100.76,
    outer_d=73,
    bore_d=43,
    axis_x=19.75,
    lower_z=-10.88,
    axis_pitch=30,
    upper_bore_pitch=58,
    groove_depth=1,
    groove_pitch=14.4,
    groove_count=13,
    passage_w=3.6,
    passage_h=13,
    passage_x=-3.47,
    passage_z=18.12,
):
    r = outer_d / 2
    ri = bore_d / 2
    upper_z = lower_z + axis_pitch
    top_z = lower_z + upper_bore_pitch
    profile = s3d.poly(
        [
            (axis_x, lower_z - ri),
            (axis_x, lower_z - r),
            s3d.arc(center=(axis_x, lower_z), r=r, start=270, end=180),
            (axis_x - r, upper_z),
            s3d.arc(center=(axis_x, upper_z), r=r, start=180, end=127),
            (axis_x - ri, top_z),
            s3d.arc(center=(axis_x, top_z), r=ri, start=180, end=270),
            (axis_x, lower_z + ri),
            s3d.arc(center=(axis_x, lower_z), r=ri, start=90, end=270),
        ]
    )
    shell = s3d.at(s3d.extrude(name, profile, length, both=True), rx=90)
    axial_passage(shell, passage_w, passage_h, passage_x, passage_z, length)
    grip_grooves(
        shell, axis_x, lower_z, upper_z, r, groove_depth, groove_pitch, groove_count, height
    )
    return shell


def axial_passage(ob, w, h, x, z, length):
    frame = s3d.Frame((x, length / 2, z), normal=(0, 1, 0), up=(0, 0, 1))
    return s3d.pocket(ob, s3d.rect(w, h), depth=length, on=frame)


def grip_grooves(ob, x, z, upper_z, r, depth, pitch, count, height):
    inner = r - depth
    profile = s3d.poly(
        [
            (x, z - inner),
            s3d.arc(center=(x, z), r=inner, start=270, end=180),
            (x - inner, upper_z),
            s3d.arc(center=(x, upper_z), r=inner, start=180, end=120),
            (x, height),
            (x - r - depth, height),
            (x - r - depth, z - r - depth),
            (x, z - r - depth),
        ]
    )
    tool = s3d.at(s3d.extrude("groove", profile, pitch / 2, both=True), rx=90)
    return s3d.cut(ob, s3d.at(tool, on=s3d.grid(1, count, 0, pitch)))
