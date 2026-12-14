import math

import sand3d as s3d


def guide_plate_alone():
    b0 = guide_plate_body()
    return s3d.assembly("guide_plate_alone", b0)


def guide_plate_body():
    return s3d.group(
        "guide_plate_body",
        s3d.transform(guide_plate("guide_plate"), x=0, y=0, z=9.62, rx=0, ry=0, rz=0),
    )


def guide_plate(
    name,
    w=91.44,
    d=104.14,
    t=17.14,
    rim=6.35,
    web=3.81,
    bore=12,
    bore_end=14,
    pitch=22.35,
    inner=14.54,
    zc=0.85,
    guide_d=3.39,
):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=10.16), t, both=True), z=zc)
    apertures(plate, w, d, t, rim, web, pitch, inner, zc)
    s3d.chamfer(plate, web / 3, edges="top")
    s3d.hole(plate, bore, on=s3d.Frame((-w / 2, 0, zc), normal=(-1, 0, 0)), depth=35.81)
    s3d.hole(plate, bore_end, on=s3d.Frame((w / 2, 0, zc), normal=(1, 0, 0)), depth=25.4)
    tool = s3d.at(
        s3d.cone("tapered_bore", 9.14, w - 35.81 - 25.4, d2=bore_end), ry=90, x=-w / 2 + 35.81, z=zc
    )
    s3d.cut(plate, tool)
    guides(plate, guide_d, pitch, d / 2 - rim, rim, t, zc)
    return plate


def apertures(plate, w, d, t, rim, web, pitch, inner, zc):
    outer = d / 2 - rim
    width = pitch - web
    for sign, angle, c in ((1, 0, 1), (-1, 30, math.sqrt(3) / 2)):
        window = s3d.at(
            s3d.extrude("window", s3d.rect(w - 2 * rim, outer - inner), t * 2, both=True),
            y=sign * (inner + outer) / 2,
            z=zc,
        )
        for count, base, direction in ((4, outer, -sign), (5, inner, sign)):
            profile = s3d.poly([(-width / 2, 0), (width / 2, 0), (0, direction * pitch * c)])
            tool = s3d.at(s3d.extrude("triangular_window", profile, t * 6, both=True), rx=-angle)
            tools = s3d.at(tool, on=s3d.grid(count, 1, pitch).move(y=sign * base, z=zc))
            for item in tools:
                s3d.intersect(item, s3d.copy(window))
            s3d.cut(plate, tools)
        s3d.delete(window)


def guides(plate, diameter, pitch, outer, rim, t, zc):
    for count, y in ((4, -pitch), (3, -outer + rim)):
        frame = s3d.Frame((0, y + t / math.sqrt(3), zc + t), normal=(0, 0.5, math.sqrt(3) / 2))
        s3d.hole(plate, diameter, on=s3d.grid(count, 1, pitch, on=frame), depth=t * 3)
