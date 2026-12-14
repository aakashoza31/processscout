import math

import sand3d as s3d


def sear_spring_alone():
    b0 = sear_spring_body()
    return s3d.assembly("sear_spring_alone", b0)


def sear_spring_body():
    return s3d.group(
        "sear_spring_body",
        s3d.transform(sear_spring("sear_spring"), x=0, y=0, z=6.15, rx=0, ry=0, rz=0),
    )


def sear_spring(
    name,
    width=22,
    length=100.19,
    height=12.3,
    thickness=1,
    fork_inner=6,
    stem=6,
    fork_end=-11.5,
    shoulder=-5.5,
    neck=2.5,
    ramp_start=-30.095,
    bend=34.5,
    heel=46.5,
    hole_d=3,
    hole_pitch=17,
    hole_inset=10,
    flat_top=0.85,
):
    end = length / 2
    plan = s3d.poly(
        [
            (-width / 2, -end),
            (-fork_inner, -end),
            (-fork_inner, fork_end),
            (0, shoulder),
            (fork_inner, fork_end),
            (fork_inner, -end),
            (width / 2, -end),
            (width / 2, shoulder),
            (stem / 2, neck),
            (stem / 2, end),
            (-stem / 2, end),
            (-stem / 2, neck),
            (-width / 2, shoulder),
        ]
    )
    blank = s3d.extrude(name, plan, height * 2, both=True)
    top = height / 2
    low = -height / 2
    side = s3d.poly(
        [
            (-end, flat_top),
            (ramp_start, flat_top),
            (fork_end, top),
            (bend, 1.85),
            (heel, low + thickness),
            (end, low + 2 * thickness),
            (end, low + thickness),
            (heel, low),
            (bend, 1.85 - thickness),
            (fork_end, top - thickness),
            (ramp_start, flat_top - thickness),
            (-end, flat_top - thickness),
        ]
    )
    tool = s3d.extrude("bend profile", side, width, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    blank = s3d.intersect(blank, tool)
    return mounting_bores(blank, hole_d, hole_pitch, -end + hole_inset)


def mounting_bores(part, diameter, pitch, y):
    return s3d.hole(part, diameter, on=s3d.grid(2, 1, pitch).move(y=y))
