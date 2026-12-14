import math

import sand3d as s3d


def threaded_sleeve_alone():
    b0 = threaded_sleeve_body()
    return s3d.assembly("threaded_sleeve_alone", b0)


def threaded_sleeve_body():
    return s3d.group(
        "threaded_sleeve_body",
        s3d.transform(threaded_sleeve("threaded_sleeve"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def threaded_sleeve(
    name,
    d=41.91,
    length=50.8,
    bore_d=24.13,
    core_d=28.1,
    neck_d=27.3,
    fin_t=0.79,
    pitch=3.97,
    neck_length=8.73,
    hole_d=1.59,
):
    sleeve = s3d.extrude(name, s3d.circle(core_d), length, both=True)
    sleeve = s3d.hole(sleeve, bore_d)
    fin = s3d.extrude("fin", s3d.circle(d), fin_t, both=True)
    fin = s3d.hole(fin, bore_d)
    fins = s3d.at(
        fin,
        on=s3d.grid(
            1,
            11,
            0,
            pitch,
            on=s3d.Frame((0, 0, length / 2 - fin_t / 2 - 5 * pitch), normal=(0, 1, 0)),
        ).turn(rx=90),
    )
    sleeve = s3d.join(sleeve, fins)
    foot = s3d.at(s3d.extrude("foot", s3d.circle(d), fin_t, both=True), z=-length / 2 + fin_t / 2)
    foot = s3d.hole(foot, bore_d)
    sleeve = s3d.join(sleeve, foot)
    return sleeve
