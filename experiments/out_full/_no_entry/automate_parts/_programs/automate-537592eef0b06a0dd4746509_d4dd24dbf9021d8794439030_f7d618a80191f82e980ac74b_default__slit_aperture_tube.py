import math

import sand3d as s3d


def slit_aperture_tube_alone():
    b0 = slit_aperture_tube_body()
    return s3d.assembly("slit_aperture_tube_alone", b0)


def slit_aperture_tube_body():
    return s3d.group(
        "slit_aperture_tube_body",
        s3d.transform(slit_aperture_tube("slit_aperture_tube"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def slit_aperture_tube(
    name, width=25, length=101.6, wall=2, slit=2.54, aperture_length=17.78, corner=1.5
):
    tube = s3d.extrude(name, s3d.rect(width, width), length, both=True)
    bore_width = width - 2 * wall
    floor = 3 * slit
    cavity = s3d.at(
        s3d.extrude("cavity", s3d.rect(bore_width, bore_width, chamfer=corner), length, both=True),
        z=floor,
    )
    s3d.cut(tube, cavity)
    trim_top(tube, width, length)
    aperture_detail(tube, width, length, wall, slit, aperture_length)
    return tube


def trim_top(ob, width, length):
    plane = s3d.Frame(origin=(0, 0, length / 2 - width / 2), normal=(-1, 0, -1))
    s3d.split(ob, plane, keep="above")


def aperture_detail(ob, width, length, wall, slit, aperture_length):
    bottom = -length / 2
    tool = s3d.at(s3d.extrude("aperture", s3d.rect(slit, aperture_length), 3 * slit), z=bottom)
    s3d.cut(ob, tool)
    gap = s3d.at(
        s3d.extrude("access_gap", s3d.rect(width, width - 2 * wall), slit), x=wall, z=bottom + slit
    )
    s3d.cut(ob, gap)
