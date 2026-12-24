"""Region matching and shape encoding for the district map. Standard library only."""


def assign(districts, names, available):
    """{district id: [geometry names]}, using every region exactly once or failing."""
    remaining = set(available) - set(names["notRegions"])
    result = {}
    for district, regions in districts.items():
        result[district] = []
        for region in regions:
            geometry = names["names"].get(region, region)
            if geometry not in remaining:
                raise ValueError(f"no unused geometry for {region} in {district}")
            remaining.remove(geometry)
            result[district].append(geometry)
    if remaining:
        raise ValueError(f"geometry not in any district: {sorted(remaining)}")
    return result


def svg_path(rings, scale):
    """Closed SVG subpaths from (longitude, latitude) rings, on an integer grid."""
    parts = []
    for ring in rings:
        points = []
        for lon, lat in ring:
            point = (round(lon * scale), round(-lat * scale))
            if not points or point != points[-1]:
                points.append(point)
        if len(points) > 1 and points[0] == points[-1]:
            points.pop()
        if len(points) < 3:
            continue
        steps = " ".join(f"{b[0] - a[0]} {b[1] - a[1]}" for a, b in zip(points, points[1:]))
        parts.append(f"M{points[0][0]} {points[0][1]}l{steps}z")
    return "".join(parts)
