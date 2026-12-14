import math

import sand3d as s3d


def studded_baseplate_alone():
    b0 = studded_baseplate_body()
    return s3d.assembly("studded_baseplate_alone", b0)


def studded_baseplate_body():
    return s3d.group(
        "studded_baseplate_body",
        s3d.transform(studded_baseplate("studded_baseplate"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def studded_baseplate(
    name, w=54.6, d=46.8, t=5, pitch=7.8, wall=1.4, stud_d=4.8, relief=1.8, tube_d=6, tube_bore=5
):
    web_top = t / 2 - relief
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d), t - relief), z=-t / 2)
    base = underside_shell(base, w, d, wall, relief, -t / 2)
    studs = s3d.at(s3d.cylinder("stud", stud_d, relief), on=s3d.grid(7, 6, pitch, pitch), z=web_top)
    base = s3d.join(base, studs)
    base = underside_tubes(base, tube_d, tube_bore, relief, pitch, -t / 2)
    base = stud_recesses(base, stud_d - 2 * wall / 2, relief / 2, pitch, web_top - wall)
    return base


def underside_shell(base, w, d, wall, depth, bottom):
    cavity = s3d.at(s3d.extrude("cavity", s3d.rect(w - 2 * wall, d - 2 * wall), depth), z=bottom)
    return s3d.cut(base, cavity)


def underside_tubes(base, diameter, bore, height, pitch, bottom):
    tube = s3d.cylinder("support tube", diameter, height)
    tube = s3d.hole(tube, bore)
    tubes = s3d.at(tube, on=s3d.grid(6, 5, pitch, pitch), z=bottom)
    return s3d.join(base, tubes)


def stud_recesses(base, diameter, depth, pitch, z):
    frame = s3d.Frame((0, 0, z), normal=(0, 0, -1))
    return s3d.hole(base, diameter, depth=depth, on=s3d.grid(7, 6, pitch, pitch, on=frame))
