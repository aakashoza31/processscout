import math

import sand3d as s3d


def part_c_alone():
    b0 = part_c_body()
    return s3d.assembly("part_c_alone", b0)


def part_c_body():
    return s3d.group(
        "part_c_body",
        s3d.transform(part_c("part_c"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def part_c(name, w=127, d=127, h=76.2, bore_d=19.05):
    flange_t = h / 4
    core_h = h - 2 * flange_t
    core_w = w - 25.4
    base = s3d.at(s3d.extrude("base", s3d.rect(w, d), flange_t, both=True), z=-h / 2 + flange_t / 2)
    top = s3d.at(s3d.extrude("top", s3d.rect(w, d), flange_t, both=True), z=h / 2 - flange_t / 2)
    core = s3d.at(s3d.extrude("core", s3d.rect(core_w, core_w), core_h, both=True))
    body = s3d.join(base, top, core)
    s3d.hole(body, bore_d, on=body.face("top"), depth=flange_t)
    passage = s3d.at(
        s3d.extrude("passage", s3d.rect(25.4, core_h / 2), d, both=True), rx=90, z=core_h / 4
    )
    s3d.cut(body, passage)
    return body
