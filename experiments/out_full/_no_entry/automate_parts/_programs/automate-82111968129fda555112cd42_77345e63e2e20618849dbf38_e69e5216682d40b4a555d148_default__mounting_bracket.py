import math

import sand3d as s3d


def mounting_bracket_alone():
    b0 = mounting_bracket_body()
    return s3d.assembly("mounting_bracket_alone", b0)


def mounting_bracket_body():
    return s3d.group(
        "mounting_bracket_body",
        s3d.transform(mounting_bracket("mounting_bracket"), x=0, y=0, z=31, rx=0, ry=0, rz=0),
    )


def mounting_bracket(
    name, w=22, d=26, h=62, web_t=8, crown_r=3, lug_w=12, lip_t=7, root_t=5, hole_d=8, pilot_d=1.84
):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - crown_r),
            s3d.arc(center=(w / 2 - crown_r, h / 2 - crown_r), r=crown_r, start=0, end=90),
            (-w / 2 + crown_r, h / 2),
            s3d.arc(center=(-w / 2 + crown_r, h / 2 - crown_r), r=crown_r, start=90, end=180),
        ]
    )
    web = s3d.at(s3d.extrude(name, outline, web_t), rx=90, y=-d / 2 + web_t)
    bracket = add_lug(web, lug_w, d, web_t, h, root_t, lip_t)
    rear = s3d.bbox(bracket, "-Y")
    s3d.hole(bracket, pilot_d, on=rear.move(y=h / 2 - 2 * web_t), depth=web_t)
    s3d.hole(bracket, hole_d, on=rear.move(y=-root_t / 2), depth=web_t)
    return bracket


def add_lug(web, width, depth, thickness, height, root, lip):
    reach = depth - thickness
    root_lug = s3d.at(
        s3d.extrude("root", s3d.rect(width, reach), root),
        y=depth / 2 - reach / 2,
        z=height / 2 - root,
    )
    tip_length = depth / 2 - (-depth / 2 + 2 * thickness)
    tip = s3d.at(
        s3d.extrude("lip", s3d.rect(width, tip_length), lip - root),
        y=depth / 2 - tip_length / 2,
        z=height / 2 - lip,
    )
    return s3d.join(web, root_lug, tip)
