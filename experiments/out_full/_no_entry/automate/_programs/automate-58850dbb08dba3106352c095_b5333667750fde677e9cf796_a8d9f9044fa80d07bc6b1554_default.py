import sand3d as s3d
import math


def adjustable_mast():
    mast_base = mast_base_body()
    sliding_beam = beam(mast_base, "sliding_beam", x=38.1, y=624.38, z=3657.6)
    return s3d.assembly("adjustable_mast", mast_base, sliding_beam)


def beam(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_beam = s3d.at(sliding_beam_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_beam, frame, kind="prismatic", range=(-1274.8, 0))
    return sliding_beam


def mast_base_body():
    mast_support_piece = mast_support("mast_support_piece")
    mast_support_piece = s3d.transform(mast_support_piece, x=-54.9, y=-290.55, z=1828.8)
    floor_piece = floor("floor_piece")
    floor_piece = s3d.transform(floor_piece, x=0, y=938.7, z=584.2)
    return s3d.group("mast_base", mast_support_piece, floor_piece)


def sliding_beam_body(name):
    piece = i_beam(f"{name}_piece")
    piece = s3d.transform(piece, x=-87.38, y=101.6, z=-319.06)
    return s3d.group(name, piece)


def mast_support(name, w=3962.04, d=1906.06, h=3657.6, timber=88.9, flange=12.7, rail_width=152.4, rail_thickness=38.1):
    mast_depth = 203.2
    mast_width = 177.8
    mast_y = d / 2 - mast_depth / 2
    mast = mast_section(name, mast_width, mast_depth, flange, h)
    mast = s3d.at(mast, y=mast_y)
    side = s3d.extrude("side", s3d.rect(rail_width, rail_thickness), h * 2 / 3, both=True)
    side = s3d.at(side, x=-306.86, y=895.88, z=-h / 10)
    other = s3d.transform(s3d.copy(side), mirror="x")
    tie = s3d.at(s3d.extrude("tie", s3d.rect(1219.2, timber), timber, both=True), y=693.67, z=18.08)
    brace = diagonal("brace", (0, 870.93, 350), (w / 2 - timber / 2, 870.93, -1585), timber, timber)
    twin = s3d.transform(s3d.copy(brace), mirror="x")
    rear = diagonal("rear", (0, 747.64, 18.08), (0, -d / 2 + timber / 2, -1585), timber, timber)
    return s3d.join(mast, side, other, tie, brace, twin, rear)


def mast_section(name, width, depth, wall, length):
    return s3d.extrude(
        name,
        s3d.poly(
            [
                (-width / 2, -depth / 2),
                (width / 2, -depth / 2),
                (width / 2, -depth / 2 + wall),
                (wall / 2, -depth / 2 + wall),
                (wall / 2, depth / 2 - wall),
                (width / 2, depth / 2 - wall),
                (width / 2, depth / 2),
                (-width / 2, depth / 2),
                (-width / 2, depth / 2 - wall),
                (-wall / 2, depth / 2 - wall),
                (-wall / 2, -depth / 2 + wall),
                (-width / 2, -depth / 2 + wall),
            ]
        ),
        length,
        both=True,
    )


def diagonal(name, start, end, width, thickness):
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    dz = end[2] - start[2]
    length = math.sqrt(dx * dx + dy * dy + dz * dz)
    beam_shape = s3d.extrude(name, s3d.rect(width, thickness), length, both=True)
    return s3d.at(beam_shape, on=s3d.Frame(tuple((a + b) / 2 for a, b in zip(start, end)), normal=(dx, dy, dz)))


def i_beam(name, w=174.77, d=203.2, length=4127.5):
    flange = 9.53
    web = 9.53
    profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (w / 2, -d / 2),
            (w / 2, -d / 2 + flange),
            (web / 2, -d / 2 + flange),
            (web / 2, d / 2 - flange),
            (w / 2, d / 2 - flange),
            (w / 2, d / 2),
            (-w / 2, d / 2),
            (-w / 2, d / 2 - flange),
            (-web / 2, d / 2 - flange),
            (-web / 2, -d / 2 + flange),
            (-w / 2, -d / 2 + flange),
        ]
    )
    return s3d.extrude(name, profile, length, both=True)


def floor(name):
    return s3d.extrude(name, s3d.rect(6096.0, 609.6), 152.4, both=True)
