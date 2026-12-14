import math

import sand3d as s3d


def e3d_v6_hotend_alone():
    b0 = e3d_v6_hotend_body()
    return s3d.assembly("e3d_v6_hotend_alone", b0)


def e3d_v6_hotend_body():
    return s3d.group(
        "e3d_v6_hotend_body",
        s3d.transform(e3d_v6_hotend("e3d_v6_hotend"), x=0, y=0, z=11.15, rx=0, ry=0, rz=0),
    )


def e3d_v6_hotend(
    name,
    width=26.65,
    length=62.3,
    height=22.3,
    pitch=2.5,
    fin_t=1,
    block_w=20,
    block_l=11.5,
    block_h=16,
    mount_d=16,
):
    axis_x = width / 2 - height / 2
    first = -11.65
    block_end = -13.65
    block = s3d.at(
        s3d.extrude(name, s3d.rect(block_w, block_l, chamfer=0.5), block_h, both=True),
        x=axis_x - 5.5,
        y=block_end - block_l / 2,
    )
    root = s3d.revolve(
        "tapered barrel",
        s3d.poly(
            [
                (0, first),
                (7.25, first),
                (4.5, first + 10 * pitch + fin_t),
                (0, first + 10 * pitch + fin_t),
            ]
        ),
    )
    root = s3d.at(root, rx=-90, x=axis_x)
    fins = s3d.at(
        s3d.cylinder("cooling fin", height, fin_t),
        rx=-90,
        on=s3d.grid(1, 11, 0, pitch).move(x=axis_x, y=first + 5 * pitch),
    )
    bridge = axial_shaft("heatbreak", 3, block_end, first, axis_x)
    mount = axial_shaft("mount flange", mount_d, 18.65, 21.65, axis_x)
    end = axial_shaft("end flange", mount_d, 28.15, length / 2, axis_x)
    neck = axial_shaft("mount neck", 12, 14.35, 28.15, axis_x)
    lip = axial_shaft("thin flange", mount_d, 16.65, 17.65, axis_x)
    nozzle = axial_shaft("nozzle hex", 7, -29.15, -26.15, axis_x)
    stem = axial_shaft("nozzle stem", 5, -26.15, -25.15, axis_x)
    tip = s3d.at(s3d.cone("nozzle tip", 1, 2, d2=7), rx=-90, x=axis_x, y=-length / 2)
    body = s3d.join(block, root, fins, bridge, mount, end, neck, lip, nozzle, stem, tip)
    return drill_features(body, axis_x, block_h, length)


def axial_shaft(name, d, start, end, x):
    return s3d.at(s3d.cylinder(name, d, end - start), rx=-90, x=x, y=start)


def drill_features(body, x, block_h, length):
    s3d.hole(body, 6.05, on=s3d.Frame((-4.83, -21.15, block_h / 2)))
    s3d.hole(body, 8, depth=6.5, on=s3d.Frame((x, length / 2, 0), normal=(0, 1, 0)))
    s3d.hole(body, 3, on=s3d.Frame((-13.325, -23.65, 0), normal=(-1, 0, 0)))
    s3d.hole(body, 3, on=s3d.Frame((-13.325, -16.9, 0), normal=(-1, 0, 0)))
    return body
