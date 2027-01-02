"""Run the merge census whole and print its counts, parameters first.

The census parameters stand on the face of gps_network_exact.merge_census:
Seat A GPS-time nanosecond ticks, window 1000000 ticks from an epoch of
1700000000 whole seconds. Seat B NTP fraction counts, the first 2^22
counts of a second whose whole count is 3900000000. Seat C positions at
picodegree steps, 1000000 steps from 33 degrees. Seat D every NMEA-grid
latitude across one degree from 33 degrees read through binary64.
"""

from gps_network_exact import merge_census


def main():
    census = merge_census()
    for seat in ("gps_time_ns_ticks", "ntp_fraction_counts",
                 "position_picodegree_grid", "position_femtodegree_grid",
                 "nmea_grid_float_excursion"):
        row = census[seat]
        print(seat, row)
    again = merge_census()
    print("reproducible_on_rerun", again == census)


if __name__ == "__main__":
    main()
