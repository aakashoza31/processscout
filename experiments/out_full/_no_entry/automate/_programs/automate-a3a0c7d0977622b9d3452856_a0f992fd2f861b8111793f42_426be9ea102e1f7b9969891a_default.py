import sand3d as s3d


def sliding_bushing_assembly():
    housing = housing_body()
    sliding_carrier = bushing(housing, "sliding_carrier", x=0.02, y=0.03, z=0.07, rx=180)
    return s3d.assembly("sliding_bushing_assembly", housing, sliding_carrier)


def bushing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_carrier = s3d.at(sliding_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_carrier, frame, kind="prismatic", range=(-3.2, 3.2))
    s3d.joint(f"{name}_spin", sliding_carrier, frame, kind="continuous")
    return sliding_carrier


def housing_body():
    bushing_housing_piece = s3d.transform(bushing_housing("bushing_housing"), x=0.02, y=0.03, z=15.86)
    return s3d.group("housing", bushing_housing_piece)


def sliding_carrier_body(name):
    sliding_carrier_piece = s3d.transform(split_bushing(f"{name}_piece"), x=0, y=0, z=-15.88)
    return s3d.group(name, sliding_carrier_piece)


def bushing_housing(name, width=16.5, height=31.75, bore=10, counterbore=13.5):
    lower_depth = 2
    upper_bore_depth = height - lower_depth
    body = s3d.extrude(name, s3d.circle(width), height, both=True)
    s3d.hole(body, counterbore, depth=upper_bore_depth, on=s3d.local(body, z=lower_depth / 2))
    s3d.hole(body, bore, depth=lower_depth, on=s3d.local(body, z=-height / 2))
    return body


def split_bushing(name):
    ob = s3d.extrude(name, s3d.circle(12.25), 31.75, both=True)
    s3d.hole(ob, 8.0)
    return s3d.at(ob)
