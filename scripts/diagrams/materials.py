"""Material textures and metal/plastic shading used by the diagrams (each SVG only gets the ones it uses)."""
ITEMS = ['<linearGradient id="pvcV"><stop offset="0" stop-color="#B9C3CF"/><stop offset=".28" stop-color="#FFFFFF"/><stop offset=".62" stop-color="#E8EDF2"/><stop offset="1" '
 'stop-color="#A9B4C1"/></linearGradient>',
 '<linearGradient id="pvcH" x2="0" y2="1"><stop offset="0" stop-color="#B9C3CF"/><stop offset=".28" stop-color="#FFFFFF"/><stop offset=".62" stop-color="#E8EDF2"/><stop offset="1" '
 'stop-color="#A9B4C1"/></linearGradient>',
 '<radialGradient id="pvcR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#E8EDF2"/><stop offset="1" stop-color="#A9B4C1"/></radialGradient>',
 '<linearGradient id="steelV"><stop offset="0" stop-color="#6B7788"/><stop offset=".28" stop-color="#E9EEF4"/><stop offset=".62" stop-color="#AEB9C6"/><stop offset="1" '
 'stop-color="#5D6878"/></linearGradient>',
 '<linearGradient id="steelH" x2="0" y2="1"><stop offset="0" stop-color="#6B7788"/><stop offset=".28" stop-color="#E9EEF4"/><stop offset=".62" stop-color="#AEB9C6"/><stop offset="1" '
 'stop-color="#5D6878"/></linearGradient>',
 '<radialGradient id="steelR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#E9EEF4"/><stop offset=".6" stop-color="#AEB9C6"/><stop offset="1" stop-color="#5D6878"/></radialGradient>',
 '<linearGradient id="concV"><stop offset="0" stop-color="#B4AFA9"/><stop offset=".28" stop-color="#D8D4CF"/><stop offset=".62" stop-color="#C6C1BB"/><stop offset="1" '
 'stop-color="#98928B"/></linearGradient>',
 '<linearGradient id="concH" x2="0" y2="1"><stop offset="0" stop-color="#B4AFA9"/><stop offset=".28" stop-color="#D8D4CF"/><stop offset=".62" stop-color="#C6C1BB"/><stop offset="1" '
 'stop-color="#98928B"/></linearGradient>',
 '<radialGradient id="concR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#D8D4CF"/><stop offset=".6" stop-color="#C6C1BB"/><stop offset="1" stop-color="#98928B"/></radialGradient>',
 '<linearGradient id="darkV"><stop offset="0" stop-color="#141C28"/><stop offset=".28" stop-color="#56657A"/><stop offset=".62" stop-color="#2B384A"/><stop offset="1" '
 'stop-color="#0E1520"/></linearGradient>',
 '<linearGradient id="darkH" x2="0" y2="1"><stop offset="0" stop-color="#141C28"/><stop offset=".28" stop-color="#56657A"/><stop offset=".62" stop-color="#2B384A"/><stop offset="1" '
 'stop-color="#0E1520"/></linearGradient>',
 '<radialGradient id="darkR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#56657A"/><stop offset=".6" stop-color="#2B384A"/><stop offset="1" stop-color="#0E1520"/></radialGradient>',
 '<linearGradient id="brassV"><stop offset="0" stop-color="#9A6A14"/><stop offset=".28" stop-color="#FBDF9A"/><stop offset=".62" stop-color="#D99A2B"/><stop offset="1" '
 'stop-color="#85590D"/></linearGradient>',
 '<linearGradient id="brassH" x2="0" y2="1"><stop offset="0" stop-color="#9A6A14"/><stop offset=".28" stop-color="#FBDF9A"/><stop offset=".62" stop-color="#D99A2B"/><stop offset="1" '
 'stop-color="#85590D"/></linearGradient>',
 '<radialGradient id="brassR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FBDF9A"/><stop offset=".6" stop-color="#D99A2B"/><stop offset="1" stop-color="#85590D"/></radialGradient>',
 '<linearGradient id="tealV"><stop offset="0" stop-color="#12333F"/><stop offset=".28" stop-color="#4C8CA2"/><stop offset=".62" stop-color="#1F4E5F"/><stop offset="1" '
 'stop-color="#0E2A34"/></linearGradient>',
 '<linearGradient id="tealH" x2="0" y2="1"><stop offset="0" stop-color="#12333F"/><stop offset=".28" stop-color="#4C8CA2"/><stop offset=".62" stop-color="#1F4E5F"/><stop offset="1" '
 'stop-color="#0E2A34"/></linearGradient>',
 '<radialGradient id="tealR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#4C8CA2"/><stop offset=".6" stop-color="#1F4E5F"/><stop offset="1" stop-color="#0E2A34"/></radialGradient>',
 '<linearGradient id="clearV"><stop offset="0" stop-color="#9CCBE6"/><stop offset=".28" stop-color="#F4FBFF"/><stop offset=".62" stop-color="#CBE8F8"/><stop offset="1" '
 'stop-color="#8CBFDC"/></linearGradient>',
 '<linearGradient id="clearH" x2="0" y2="1"><stop offset="0" stop-color="#9CCBE6"/><stop offset=".28" stop-color="#F4FBFF"/><stop offset=".62" stop-color="#CBE8F8"/><stop offset="1" '
 'stop-color="#8CBFDC"/></linearGradient>',
 '<radialGradient id="clearR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#F4FBFF"/><stop offset=".6" stop-color="#CBE8F8"/><stop offset="1" stop-color="#8CBFDC"/></radialGradient>',
 '<linearGradient id="greenV"><stop offset="0" stop-color="#0D6B31"/><stop offset=".28" stop-color="#6FDB97"/><stop offset=".62" stop-color="#1FA150"/><stop offset="1" '
 'stop-color="#0A5526"/></linearGradient>',
 '<linearGradient id="greenH" x2="0" y2="1"><stop offset="0" stop-color="#0D6B31"/><stop offset=".28" stop-color="#6FDB97"/><stop offset=".62" stop-color="#1FA150"/><stop offset="1" '
 'stop-color="#0A5526"/></linearGradient>',
 '<radialGradient id="greenR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#6FDB97"/><stop offset=".6" stop-color="#1FA150"/><stop offset="1" stop-color="#0A5526"/></radialGradient>',
 '<linearGradient id="redmV"><stop offset="0" stop-color="#8F1717"/><stop offset=".28" stop-color="#F68C8C"/><stop offset=".62" stop-color="#D22B2B"/><stop offset="1" '
 'stop-color="#7A1010"/></linearGradient>',
 '<linearGradient id="redmH" x2="0" y2="1"><stop offset="0" stop-color="#8F1717"/><stop offset=".28" stop-color="#F68C8C"/><stop offset=".62" stop-color="#D22B2B"/><stop offset="1" '
 'stop-color="#7A1010"/></linearGradient>',
 '<radialGradient id="redmR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#F68C8C"/><stop offset=".6" stop-color="#D22B2B"/><stop offset="1" stop-color="#7A1010"/></radialGradient>',
 '<linearGradient id="blueV"><stop offset="0" stop-color="#0A5F8C"/><stop offset=".28" stop-color="#8FD8FB"/><stop offset=".62" stop-color="#1597D6"/><stop offset="1" '
 'stop-color="#084C70"/></linearGradient>',
 '<linearGradient id="blueH" x2="0" y2="1"><stop offset="0" stop-color="#0A5F8C"/><stop offset=".28" stop-color="#8FD8FB"/><stop offset=".62" stop-color="#1597D6"/><stop offset="1" '
 'stop-color="#084C70"/></linearGradient>',
 '<radialGradient id="blueR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#8FD8FB"/><stop offset=".6" stop-color="#1597D6"/><stop offset="1" stop-color="#084C70"/></radialGradient>',
 '<linearGradient id="violetV"><stop offset="0" stop-color="#4C1D95"/><stop offset=".28" stop-color="#B79AF7"/><stop offset=".62" stop-color="#7C3AED"/><stop offset="1" '
 'stop-color="#3B1575"/></linearGradient>',
 '<linearGradient id="violetH" x2="0" y2="1"><stop offset="0" stop-color="#4C1D95"/><stop offset=".28" stop-color="#B79AF7"/><stop offset=".62" stop-color="#7C3AED"/><stop offset="1" '
 'stop-color="#3B1575"/></linearGradient>',
 '<radialGradient id="violetR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#B79AF7"/><stop offset=".6" stop-color="#7C3AED"/><stop offset="1" stop-color="#3B1575"/></radialGradient>',
 '<linearGradient id="cyl"><stop offset="0" stop-color="#0B1B2B" stop-opacity=".38"/><stop offset=".2" stop-color="#fff" stop-opacity=".10"/><stop offset=".32" stop-color="#fff" '
 'stop-opacity=".5"/><stop offset=".5" stop-color="#fff" stop-opacity=".04"/><stop offset="1" stop-color="#0B1B2B" stop-opacity=".42"/></linearGradient>',
 '<linearGradient id="wat" x2="0" y2="1"><stop offset="0" stop-color="#A5DBF7"/><stop offset="1" stop-color="#4AA6D6"/></linearGradient>',
 '<linearGradient id="effg" x2="0" y2="1"><stop offset="0" stop-color="#C3CFAE"/><stop offset="1" stop-color="#93A67F"/></linearGradient>',
 '<linearGradient id="grs" x2="0" y2="1"><stop offset="0" stop-color="#8CC152"/><stop offset="1" stop-color="#4B8A22"/></linearGradient>',
 '<linearGradient id="deep" x2="0" y2="1"><stop offset="0" stop-color="#2A1A08" stop-opacity="0"/><stop offset="1" stop-color="#2A1A08" stop-opacity=".22"/></linearGradient>',
 '<linearGradient id="roofg" x2="0" y2="1"><stop offset="0" stop-color="#6B7686"/><stop offset="1" stop-color="#465160"/></linearGradient>',
 '<pattern id="shingle" width="22" height="14" patternUnits="userSpaceOnUse"><path d="M0 7H22M0 14H22M6 0V7M17 7V14" stroke="#2F3947" stroke-opacity=".45" stroke-width="1"/></pattern>',
 '<pattern id="siding" width="40" height="11" patternUnits="userSpaceOnUse"><rect width="40" height="11" fill="#F7F4EC"/><path d="M0 10.5H40" stroke="#CFC8B6" stroke-width="1.2"/></pattern>',
 '<radialGradient id="glass" cx=".35" cy=".28" r=".85"><stop offset="0" stop-color="#fff"/><stop offset=".75" stop-color="#F4F7FA"/><stop offset="1" stop-color="#D5DCE4"/></radialGradient>',
 '<pattern id="soil" width="72" height="60" patternUnits="userSpaceOnUse"><rect width="72" height="60" fill="#CDB08A"/><ellipse cx="25.4" cy="13.2" rx="2.0" ry="1.3" fill="#B3936A" '
 'transform="rotate(93 25.4 13.2)"/><ellipse cx="41.0" cy="49.7" rx="1.3" ry="0.8" fill="#A58560" transform="rotate(17 41.0 49.7)"/><ellipse cx="20.4" cy="32.5" rx="1.1" ry="0.9" fill="#BC9D75" '
 'transform="rotate(161 20.4 32.5)"/><ellipse cx="43.6" cy="51.5" rx="1.9" ry="1.4" fill="#BC9D75" transform="rotate(11 43.6 51.5)"/><ellipse cx="39.4" cy="12.4" rx="1.7" ry="1.3" fill="#DCC4A2" '
 'transform="rotate(143 39.4 12.4)"/><ellipse cx="55.0" cy="14.7" rx="1.9" ry="1.6" fill="#DCC4A2" transform="rotate(24 55.0 14.7)"/><ellipse cx="38.9" cy="9.0" rx="1.1" ry="0.7" fill="#A58560" '
 'transform="rotate(80 38.9 9.0)"/><ellipse cx="33.9" cy="50.3" rx="1.6" ry="1.1" fill="#BC9D75" transform="rotate(62 33.9 50.3)"/><ellipse cx="10.9" cy="20.4" rx="1.8" ry="1.3" fill="#A58560" '
 'transform="rotate(73 10.9 20.4)"/><ellipse cx="42.5" cy="9.5" rx="1.8" ry="1.2" fill="#DCC4A2" transform="rotate(38 42.5 9.5)"/><ellipse cx="62.0" cy="26.2" rx="2.5" ry="1.6" fill="#DCC4A2" '
 'transform="rotate(87 62.0 26.2)"/><ellipse cx="47.7" cy="34.5" rx="1.9" ry="1.5" fill="#B3936A" transform="rotate(69 47.7 34.5)"/><ellipse cx="34.4" cy="37.9" rx="1.1" ry="0.9" fill="#A58560" '
 'transform="rotate(72 34.4 37.9)"/><ellipse cx="49.0" cy="48.6" rx="1.6" ry="1.4" fill="#DCC4A2" transform="rotate(43 49.0 48.6)"/><ellipse cx="42.7" cy="29.7" rx="1.3" ry="0.9" fill="#BC9D75" '
 'transform="rotate(101 42.7 29.7)"/><ellipse cx="29.5" cy="47.8" rx="1.1" ry="0.9" fill="#DCC4A2" transform="rotate(35 29.5 47.8)"/><ellipse cx="55.2" cy="47.5" rx="1.4" ry="1.1" fill="#DCC4A2" '
 'transform="rotate(97 55.2 47.5)"/><ellipse cx="63.5" cy="13.2" rx="1.3" ry="0.9" fill="#BC9D75" transform="rotate(3 63.5 13.2)"/><ellipse cx="35.1" cy="34.3" rx="1.4" ry="0.9" fill="#A58560" '
 'transform="rotate(136 35.1 34.3)"/><ellipse cx="28.2" cy="33.2" rx="2.5" ry="2.1" fill="#B3936A" transform="rotate(116 28.2 33.2)"/><ellipse cx="60.0" cy="43.4" rx="2.4" ry="2.1" fill="#A58560" '
 'transform="rotate(101 60.0 43.4)"/><ellipse cx="29.9" cy="11.0" rx="2.0" ry="1.3" fill="#B3936A" transform="rotate(53 29.9 11.0)"/><ellipse cx="32.4" cy="11.3" rx="2.0" ry="1.2" fill="#BC9D75" '
 'transform="rotate(137 32.4 11.3)"/><ellipse cx="12.1" cy="23.5" rx="1.0" ry="0.9" fill="#A58560" transform="rotate(38 12.1 23.5)"/><ellipse cx="44.1" cy="51.9" rx="2.0" ry="1.5" fill="#B3936A" '
 'transform="rotate(124 44.1 51.9)"/><ellipse cx="65.6" cy="28.4" rx="1.8" ry="1.1" fill="#B3936A" transform="rotate(87 65.6 28.4)"/><ellipse cx="50.4" cy="29.0" rx="3.9" ry="3.1" fill="#97775A" '
 'transform="rotate(135 50.4 29.0)"/><ellipse cx="27.7" cy="39.1" rx="4.3" ry="3.7" fill="#E3D0B3" transform="rotate(164 27.7 39.1)"/><ellipse cx="57.8" cy="39.4" rx="3.2" ry="2.3" fill="#97775A" '
 'transform="rotate(91 57.8 39.4)"/><ellipse cx="52.3" cy="31.6" rx="4.0" ry="2.9" fill="#97775A" transform="rotate(156 52.3 31.6)"/><ellipse cx="54.7" cy="53.3" rx="4.2" ry="3.7" fill="#E3D0B3" '
 'transform="rotate(58 54.7 53.3)"/></pattern>',
 '<pattern id="gravel" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="#6F7680"/><ellipse cx="5.0" cy="5.6" rx="4.2" ry="4.2" fill="#8F979F" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="14.3" cy="5.3" rx="4.6" ry="3.9" fill="#8F979F" stroke="#5B626B" stroke-width=".6"/><ellipse cx="24.7" cy="5.2" rx="5.2" ry="4.3" fill="#C2C8CE" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="35.0" cy="6.2" rx="4.4" ry="4.0" fill="#A9B0B8" stroke="#5B626B" stroke-width=".6"/><ellipse cx="45.4" cy="5.7" rx="4.6" ry="3.7" fill="#A9B0B8" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="54.8" cy="5.6" rx="5.2" ry="4.6" fill="#C2C8CE" stroke="#5B626B" stroke-width=".6"/><ellipse cx="5.3" cy="14.0" rx="4.5" ry="4.5" fill="#B5AFA5" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="15.6" cy="14.0" rx="4.5" ry="3.7" fill="#C2C8CE" stroke="#5B626B" stroke-width=".6"/><ellipse cx="25.2" cy="14.9" rx="3.9" ry="3.6" fill="#9AA1A9" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="36.2" cy="15.4" rx="5.1" ry="4.3" fill="#9AA1A9" stroke="#5B626B" stroke-width=".6"/><ellipse cx="43.9" cy="15.7" rx="4.7" ry="4.4" fill="#A9B0B8" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="55.4" cy="14.8" rx="4.6" ry="4.5" fill="#C2C8CE" stroke="#5B626B" stroke-width=".6"/><ellipse cx="4.3" cy="25.0" rx="3.9" ry="3.7" fill="#8F979F" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="14.8" cy="24.1" rx="4.3" ry="4.2" fill="#8F979F" stroke="#5B626B" stroke-width=".6"/><ellipse cx="25.4" cy="25.8" rx="5.2" ry="4.6" fill="#9AA1A9" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="34.2" cy="25.0" rx="4.1" ry="4.0" fill="#C2C8CE" stroke="#5B626B" stroke-width=".6"/><ellipse cx="45.7" cy="24.2" rx="4.8" ry="3.9" fill="#9AA1A9" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="55.1" cy="24.6" rx="4.9" ry="4.4" fill="#9AA1A9" stroke="#5B626B" stroke-width=".6"/><ellipse cx="5.7" cy="35.9" rx="4.6" ry="3.6" fill="#C2C8CE" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="15.7" cy="35.0" rx="4.3" ry="3.9" fill="#A9B0B8" stroke="#5B626B" stroke-width=".6"/><ellipse cx="25.3" cy="35.0" rx="4.5" ry="4.0" fill="#8F979F" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="35.1" cy="34.9" rx="4.5" ry="4.5" fill="#9AA1A9" stroke="#5B626B" stroke-width=".6"/><ellipse cx="46.1" cy="34.4" rx="5.1" ry="4.6" fill="#C2C8CE" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="54.1" cy="34.1" rx="5.1" ry="4.5" fill="#A9B0B8" stroke="#5B626B" stroke-width=".6"/><ellipse cx="4.8" cy="44.3" rx="4.8" ry="4.1" fill="#A9B0B8" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="14.2" cy="45.5" rx="5.2" ry="4.8" fill="#C2C8CE" stroke="#5B626B" stroke-width=".6"/><ellipse cx="24.1" cy="44.9" rx="4.3" ry="4.0" fill="#A9B0B8" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="35.0" cy="46.2" rx="4.5" ry="4.3" fill="#C2C8CE" stroke="#5B626B" stroke-width=".6"/><ellipse cx="46.2" cy="44.8" rx="4.9" ry="4.3" fill="#8F979F" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="55.5" cy="43.8" rx="4.3" ry="3.9" fill="#B5AFA5" stroke="#5B626B" stroke-width=".6"/><ellipse cx="4.9" cy="55.0" rx="4.9" ry="4.1" fill="#A9B0B8" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="16.0" cy="54.3" rx="4.1" ry="3.9" fill="#A9B0B8" stroke="#5B626B" stroke-width=".6"/><ellipse cx="23.9" cy="55.7" rx="4.3" ry="3.6" fill="#C2C8CE" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="35.8" cy="55.0" rx="5.0" ry="5.0" fill="#B5AFA5" stroke="#5B626B" stroke-width=".6"/><ellipse cx="46.0" cy="55.2" rx="4.1" ry="3.8" fill="#A9B0B8" stroke="#5B626B" '
 'stroke-width=".6"/><ellipse cx="55.7" cy="54.2" rx="4.3" ry="4.2" fill="#8F979F" stroke="#5B626B" stroke-width=".6"/></pattern>',
 '<pattern id="sand" width="48" height="48" patternUnits="userSpaceOnUse"><rect width="48" height="48" fill="#E9D29B"/><ellipse cx="39.8" cy="28.8" rx="1.2" ry="0.7" fill="#F5E6BF" '
 'transform="rotate(17 39.8 28.8)"/><ellipse cx="15.5" cy="10.4" rx="0.6" ry="0.6" fill="#DEC384" transform="rotate(68 15.5 10.4)"/><ellipse cx="28.4" cy="7.6" rx="1.1" ry="1.0" fill="#F5E6BF" '
 'transform="rotate(67 28.4 7.6)"/><ellipse cx="7.8" cy="13.3" rx="0.8" ry="0.6" fill="#F5E6BF" transform="rotate(74 7.8 13.3)"/><ellipse cx="22.0" cy="30.2" rx="0.8" ry="0.7" fill="#C6A560" '
 'transform="rotate(9 22.0 30.2)"/><ellipse cx="6.6" cy="32.4" rx="1.0" ry="0.7" fill="#DEC384" transform="rotate(62 6.6 32.4)"/><ellipse cx="39.6" cy="9.8" rx="1.2" ry="0.9" fill="#DEC384" '
 'transform="rotate(139 39.6 9.8)"/><ellipse cx="36.0" cy="20.2" rx="1.0" ry="0.8" fill="#F5E6BF" transform="rotate(87 36.0 20.2)"/><ellipse cx="13.2" cy="37.7" rx="1.1" ry="0.7" fill="#C6A560" '
 'transform="rotate(13 13.2 37.7)"/><ellipse cx="36.1" cy="6.5" rx="1.0" ry="0.9" fill="#DEC384" transform="rotate(41 36.1 6.5)"/><ellipse cx="8.0" cy="29.9" rx="0.9" ry="0.7" fill="#C6A560" '
 'transform="rotate(153 8.0 29.9)"/><ellipse cx="14.7" cy="16.6" rx="0.9" ry="0.6" fill="#DEC384" transform="rotate(0 14.7 16.6)"/><ellipse cx="15.5" cy="40.6" rx="1.3" ry="1.0" fill="#F5E6BF" '
 'transform="rotate(8 15.5 40.6)"/><ellipse cx="40.8" cy="17.1" rx="0.8" ry="0.5" fill="#DEC384" transform="rotate(21 40.8 17.1)"/><ellipse cx="23.1" cy="24.1" rx="0.7" ry="0.6" fill="#D3B673" '
 'transform="rotate(23 23.1 24.1)"/><ellipse cx="15.5" cy="9.2" rx="0.9" ry="0.5" fill="#D3B673" transform="rotate(76 15.5 9.2)"/><ellipse cx="17.0" cy="14.4" rx="1.0" ry="0.8" fill="#F5E6BF" '
 'transform="rotate(168 17.0 14.4)"/><ellipse cx="38.1" cy="34.2" rx="1.0" ry="0.9" fill="#DEC384" transform="rotate(38 38.1 34.2)"/><ellipse cx="16.2" cy="28.3" rx="0.7" ry="0.6" fill="#DEC384" '
 'transform="rotate(129 16.2 28.3)"/><ellipse cx="11.0" cy="24.9" rx="1.0" ry="0.9" fill="#D3B673" transform="rotate(149 11.0 24.9)"/><ellipse cx="34.7" cy="31.6" rx="1.3" ry="1.0" fill="#D3B673" '
 'transform="rotate(7 34.7 31.6)"/><ellipse cx="7.5" cy="28.9" rx="1.3" ry="0.9" fill="#DEC384" transform="rotate(142 7.5 28.9)"/><ellipse cx="7.8" cy="6.7" rx="1.0" ry="0.7" fill="#C6A560" '
 'transform="rotate(0 7.8 6.7)"/><ellipse cx="22.5" cy="8.5" rx="1.3" ry="1.1" fill="#D3B673" transform="rotate(168 22.5 8.5)"/><ellipse cx="24.9" cy="32.8" rx="0.9" ry="0.8" fill="#C6A560" '
 'transform="rotate(60 24.9 32.8)"/><ellipse cx="32.3" cy="13.4" rx="1.1" ry="1.1" fill="#DEC384" transform="rotate(97 32.3 13.4)"/><ellipse cx="8.8" cy="38.8" rx="0.8" ry="0.5" fill="#F5E6BF" '
 'transform="rotate(19 8.8 38.8)"/><ellipse cx="27.6" cy="17.9" rx="1.1" ry="0.9" fill="#F5E6BF" transform="rotate(3 27.6 17.9)"/><ellipse cx="23.4" cy="23.5" rx="1.3" ry="0.8" fill="#F5E6BF" '
 'transform="rotate(125 23.4 23.5)"/><ellipse cx="16.5" cy="24.6" rx="0.9" ry="0.7" fill="#D3B673" transform="rotate(140 16.5 24.6)"/><ellipse cx="13.2" cy="41.2" rx="1.3" ry="0.8" fill="#DEC384" '
 'transform="rotate(19 13.2 41.2)"/><ellipse cx="35.5" cy="40.9" rx="0.9" ry="0.6" fill="#F5E6BF" transform="rotate(53 35.5 40.9)"/><ellipse cx="8.7" cy="9.3" rx="1.1" ry="0.8" fill="#C6A560" '
 'transform="rotate(33 8.7 9.3)"/><ellipse cx="27.7" cy="28.7" rx="0.8" ry="0.5" fill="#C6A560" transform="rotate(59 27.7 28.7)"/><ellipse cx="23.9" cy="37.5" rx="0.9" ry="0.6" fill="#DEC384" '
 'transform="rotate(115 23.9 37.5)"/><ellipse cx="20.6" cy="32.2" rx="0.9" ry="0.7" fill="#D3B673" transform="rotate(84 20.6 32.2)"/><ellipse cx="6.1" cy="33.0" rx="1.2" ry="0.8" fill="#F5E6BF" '
 'transform="rotate(3 6.1 33.0)"/><ellipse cx="38.5" cy="16.4" rx="0.9" ry="0.6" fill="#D3B673" transform="rotate(92 38.5 16.4)"/><ellipse cx="39.3" cy="33.2" rx="1.2" ry="0.8" fill="#D3B673" '
 'transform="rotate(169 39.3 33.2)"/><ellipse cx="16.3" cy="39.7" rx="0.8" ry="0.5" fill="#C6A560" transform="rotate(48 16.3 39.7)"/><ellipse cx="33.8" cy="34.3" rx="0.9" ry="0.5" fill="#DEC384" '
 'transform="rotate(141 33.8 34.3)"/><ellipse cx="25.8" cy="31.9" rx="0.6" ry="0.5" fill="#DEC384" transform="rotate(157 25.8 31.9)"/><ellipse cx="33.1" cy="29.2" rx="0.8" ry="0.5" fill="#F5E6BF" '
 'transform="rotate(43 33.1 29.2)"/><ellipse cx="23.0" cy="18.4" rx="0.8" ry="0.7" fill="#C6A560" transform="rotate(103 23.0 18.4)"/><ellipse cx="29.6" cy="16.8" rx="1.0" ry="0.7" fill="#F5E6BF" '
 'transform="rotate(164 29.6 16.8)"/><ellipse cx="11.8" cy="13.5" rx="1.2" ry="1.0" fill="#F5E6BF" transform="rotate(115 11.8 13.5)"/><ellipse cx="38.6" cy="41.9" rx="0.9" ry="0.6" fill="#F5E6BF" '
 'transform="rotate(62 38.6 41.9)"/><ellipse cx="9.3" cy="18.3" rx="0.7" ry="0.5" fill="#C6A560" transform="rotate(145 9.3 18.3)"/><ellipse cx="13.3" cy="6.7" rx="1.2" ry="0.9" fill="#F5E6BF" '
 'transform="rotate(96 13.3 6.7)"/><ellipse cx="15.7" cy="33.1" rx="0.9" ry="0.8" fill="#C6A560" transform="rotate(32 15.7 33.1)"/><ellipse cx="30.7" cy="25.1" rx="1.2" ry="1.0" fill="#D3B673" '
 'transform="rotate(69 30.7 25.1)"/><ellipse cx="38.3" cy="19.8" rx="1.1" ry="0.8" fill="#C6A560" transform="rotate(5 38.3 19.8)"/><ellipse cx="10.6" cy="21.3" rx="1.1" ry="1.0" fill="#DEC384" '
 'transform="rotate(0 10.6 21.3)"/><ellipse cx="8.6" cy="39.5" rx="1.2" ry="1.0" fill="#DEC384" transform="rotate(114 8.6 39.5)"/><ellipse cx="14.9" cy="9.9" rx="0.7" ry="0.6" fill="#D3B673" '
 'transform="rotate(165 14.9 9.9)"/><ellipse cx="36.5" cy="38.2" rx="0.7" ry="0.6" fill="#D3B673" transform="rotate(32 36.5 38.2)"/><ellipse cx="14.4" cy="39.1" rx="1.1" ry="0.7" fill="#F5E6BF" '
 'transform="rotate(160 14.4 39.1)"/><ellipse cx="15.1" cy="28.9" rx="1.1" ry="0.7" fill="#D3B673" transform="rotate(76 15.1 28.9)"/><ellipse cx="24.9" cy="27.0" rx="0.9" ry="0.6" fill="#D3B673" '
 'transform="rotate(2 24.9 27.0)"/><ellipse cx="25.3" cy="41.9" rx="0.8" ry="0.6" fill="#F5E6BF" transform="rotate(121 25.3 41.9)"/></pattern>',
 '<pattern id="clay" width="80" height="26" patternUnits="userSpaceOnUse"><rect width="80" height="26" fill="#B57F58"/><path d="M0 6Q20 3 40 6T80 6M0 15Q20 18 40 15T80 15M0 23Q20 21 40 23T80 23" '
 'fill="none" stroke="#97643F" stroke-width="1.5"/><path d="M0 10Q20 8 40 10T80 10" fill="none" stroke="#CB9873" stroke-width="1.2"/></pattern>',
 '<pattern id="rock" width="90" height="54" patternUnits="userSpaceOnUse"><rect width="90" height="54" fill="#A7AFB9"/><path d="M0 0H90M0 27H90M0 54H90M30 0V27M72 0V27M12 27V54M54 27V54" '
 'stroke="#7C8694" stroke-width="1.6"/><path d="M4 6l14 3M40 18l18-4M20 44l18 3M62 36l16 5M78 9l8 8" stroke="#8F98A5" stroke-width="1.2" fill="none"/><path d="M1 1.5H29M31 1.5H71M73 1.5H89M1 '
 '28.5H11M13 28.5H53M55 28.5H89" stroke="#C3CAD2" stroke-width="1.2"/></pattern>',
 '<pattern id="aquifer" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="#6FB9DF"/><ellipse cx="6.1" cy="4.9" rx="4.3" ry="3.8" fill="#E6D6B4" stroke="#4C93B8" '
 'stroke-width=".7"/><ellipse cx="17.3" cy="6.9" rx="3.7" ry="3.4" fill="#D8C49C" stroke="#4C93B8" stroke-width=".7"/><ellipse cx="30.4" cy="7.0" rx="4.0" ry="3.3" fill="#D8C49C" stroke="#4C93B8" '
 'stroke-width=".7"/><ellipse cx="42.5" cy="5.7" rx="4.6" ry="4.0" fill="#D8C49C" stroke="#4C93B8" stroke-width=".7"/><ellipse cx="54.6" cy="6.0" rx="4.7" ry="3.9" fill="#C9B58D" stroke="#4C93B8" '
 'stroke-width=".7"/><ellipse cx="6.8" cy="17.4" rx="4.0" ry="3.3" fill="#E6D6B4" stroke="#4C93B8" stroke-width=".7"/><ellipse cx="18.3" cy="18.3" rx="3.8" ry="3.7" fill="#BCA982" stroke="#4C93B8" '
 'stroke-width=".7"/><ellipse cx="30.4" cy="19.1" rx="4.2" ry="3.4" fill="#BCA982" stroke="#4C93B8" stroke-width=".7"/><ellipse cx="40.9" cy="18.2" rx="3.7" ry="3.2" fill="#D8C49C" stroke="#4C93B8" '
 'stroke-width=".7"/><ellipse cx="53.9" cy="18.5" rx="3.9" ry="3.3" fill="#D8C49C" stroke="#4C93B8" stroke-width=".7"/><ellipse cx="7.0" cy="29.6" rx="5.0" ry="4.1" fill="#BCA982" stroke="#4C93B8" '
 'stroke-width=".7"/><ellipse cx="18.4" cy="29.7" rx="3.6" ry="3.1" fill="#E6D6B4" stroke="#4C93B8" stroke-width=".7"/><ellipse cx="29.1" cy="29.0" rx="4.2" ry="3.4" fill="#BCA982" stroke="#4C93B8" '
 'stroke-width=".7"/><ellipse cx="41.1" cy="31.1" rx="4.9" ry="4.1" fill="#E6D6B4" stroke="#4C93B8" stroke-width=".7"/><ellipse cx="53.5" cy="30.7" rx="4.7" ry="3.7" fill="#BCA982" stroke="#4C93B8" '
 'stroke-width=".7"/><ellipse cx="6.1" cy="41.9" rx="3.9" ry="3.3" fill="#BCA982" stroke="#4C93B8" stroke-width=".7"/><ellipse cx="17.8" cy="42.7" rx="3.6" ry="3.5" fill="#D8C49C" stroke="#4C93B8" '
 'stroke-width=".7"/><ellipse cx="29.9" cy="42.7" rx="4.1" ry="3.3" fill="#C9B58D" stroke="#4C93B8" stroke-width=".7"/><ellipse cx="43.0" cy="41.6" rx="4.6" ry="3.9" fill="#D8C49C" stroke="#4C93B8" '
 'stroke-width=".7"/><ellipse cx="54.5" cy="41.6" rx="4.0" ry="3.3" fill="#D8C49C" stroke="#4C93B8" stroke-width=".7"/><ellipse cx="6.2" cy="54.7" rx="4.6" ry="4.6" fill="#D8C49C" stroke="#4C93B8" '
 'stroke-width=".7"/><ellipse cx="17.4" cy="53.9" rx="3.6" ry="3.6" fill="#BCA982" stroke="#4C93B8" stroke-width=".7"/><ellipse cx="31.0" cy="54.8" rx="4.7" ry="3.8" fill="#BCA982" stroke="#4C93B8" '
 'stroke-width=".7"/><ellipse cx="42.7" cy="54.6" rx="3.9" ry="3.7" fill="#C9B58D" stroke="#4C93B8" stroke-width=".7"/><ellipse cx="53.6" cy="53.6" rx="4.5" ry="3.8" fill="#D8C49C" stroke="#4C93B8" '
 'stroke-width=".7"/></pattern>',
 '<pattern id="resin" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#C98A1E"/><ellipse cx="3.7" cy="3.5" rx="3.5" ry="3.1" fill="#E3A02B"/><ellipse '
 'cx="12.1" cy="3.6" rx="3.1" ry="3.1" fill="#F2B63C"/><ellipse cx="19.4" cy="3.9" rx="3.9" ry="3.1" fill="#F8CB62"/><ellipse cx="29.1" cy="3.9" rx="3.9" ry="3.1" fill="#F8CB62"/><ellipse cx="36.4" '
 'cy="4.6" rx="3.6" ry="3.5" fill="#E3A02B"/><ellipse cx="4.7" cy="11.5" rx="3.7" ry="3.1" fill="#F8CB62"/><ellipse cx="12.6" cy="11.3" rx="3.4" ry="2.8" fill="#F2B63C"/><ellipse cx="19.5" cy="13.0" '
 'rx="3.3" ry="2.7" fill="#F2B63C"/><ellipse cx="29.2" cy="12.0" rx="3.4" ry="2.8" fill="#F2B63C"/><ellipse cx="36.4" cy="11.0" rx="3.6" ry="3.2" fill="#F2B63C"/><ellipse cx="5.0" cy="18.9" rx="3.8" '
 'ry="3.2" fill="#F2B63C"/><ellipse cx="12.2" cy="20.8" rx="3.1" ry="2.6" fill="#F2B63C"/><ellipse cx="20.9" cy="19.9" rx="3.4" ry="2.8" fill="#E3A02B"/><ellipse cx="27.1" cy="20.2" rx="3.9" '
 'ry="3.5" fill="#F2B63C"/><ellipse cx="35.6" cy="18.9" rx="3.1" ry="3.1" fill="#F2B63C"/><ellipse cx="4.4" cy="27.3" rx="3.6" ry="2.8" fill="#F8CB62"/><ellipse cx="11.7" cy="28.3" rx="3.4" ry="2.7" '
 'fill="#F2B63C"/><ellipse cx="20.1" cy="27.0" rx="3.7" ry="3.0" fill="#F8CB62"/><ellipse cx="27.2" cy="28.1" rx="3.6" ry="3.4" fill="#F8CB62"/><ellipse cx="35.8" cy="27.5" rx="3.7" ry="3.1" '
 'fill="#F2B63C"/><ellipse cx="4.2" cy="35.7" rx="3.3" ry="2.9" fill="#F8CB62"/><ellipse cx="11.7" cy="35.8" rx="3.6" ry="3.6" fill="#F8CB62"/><ellipse cx="19.8" cy="36.2" rx="3.8" ry="3.3" '
 'fill="#F8CB62"/><ellipse cx="27.2" cy="34.8" rx="3.5" ry="3.1" fill="#E3A02B"/><ellipse cx="35.8" cy="36.2" rx="3.7" ry="3.7" fill="#E3A02B"/></pattern>',
 '<pattern id="carbon" width="44" height="44" patternUnits="userSpaceOnUse"><rect width="44" height="44" fill="#161B22"/><ellipse cx="22.1" cy="10.7" rx="1.7" ry="1.3" fill="#3A434F" '
 'transform="rotate(27 22.1 10.7)"/><ellipse cx="18.3" cy="30.1" rx="2.5" ry="2.2" fill="#505B68" transform="rotate(32 18.3 30.1)"/><ellipse cx="32.8" cy="7.4" rx="2.7" ry="1.9" fill="#0C1015" '
 'transform="rotate(22 32.8 7.4)"/><ellipse cx="34.9" cy="25.9" rx="2.5" ry="1.7" fill="#2A313A" transform="rotate(158 34.9 25.9)"/><ellipse cx="18.9" cy="33.1" rx="2.5" ry="1.7" fill="#2A313A" '
 'transform="rotate(10 18.9 33.1)"/><ellipse cx="18.8" cy="22.6" rx="1.8" ry="1.2" fill="#2A313A" transform="rotate(49 18.8 22.6)"/><ellipse cx="7.3" cy="24.0" rx="2.4" ry="1.5" fill="#505B68" '
 'transform="rotate(30 7.3 24.0)"/><ellipse cx="18.5" cy="20.6" rx="2.6" ry="2.2" fill="#0C1015" transform="rotate(78 18.5 20.6)"/><ellipse cx="24.6" cy="19.6" rx="2.3" ry="1.7" fill="#0C1015" '
 'transform="rotate(45 24.6 19.6)"/><ellipse cx="6.7" cy="25.8" rx="2.0" ry="1.4" fill="#0C1015" transform="rotate(45 6.7 25.8)"/><ellipse cx="31.9" cy="18.8" rx="1.3" ry="0.9" fill="#505B68" '
 'transform="rotate(23 31.9 18.8)"/><ellipse cx="31.7" cy="22.1" rx="2.3" ry="1.4" fill="#2A313A" transform="rotate(21 31.7 22.1)"/><ellipse cx="35.5" cy="16.0" rx="2.4" ry="1.5" fill="#0C1015" '
 'transform="rotate(167 35.5 16.0)"/><ellipse cx="36.4" cy="10.4" rx="2.6" ry="2.4" fill="#3A434F" transform="rotate(49 36.4 10.4)"/><ellipse cx="10.2" cy="34.3" rx="1.7" ry="1.5" fill="#2A313A" '
 'transform="rotate(56 10.2 34.3)"/><ellipse cx="8.1" cy="17.2" rx="2.4" ry="1.6" fill="#505B68" transform="rotate(116 8.1 17.2)"/><ellipse cx="10.6" cy="22.1" rx="2.7" ry="1.8" fill="#505B68" '
 'transform="rotate(157 10.6 22.1)"/><ellipse cx="22.2" cy="16.2" rx="1.3" ry="0.8" fill="#2A313A" transform="rotate(162 22.2 16.2)"/><ellipse cx="36.0" cy="27.7" rx="2.6" ry="1.7" fill="#505B68" '
 'transform="rotate(29 36.0 27.7)"/><ellipse cx="30.6" cy="7.6" rx="2.6" ry="2.4" fill="#0C1015" transform="rotate(142 30.6 7.6)"/><ellipse cx="22.7" cy="28.0" rx="2.6" ry="1.8" fill="#0C1015" '
 'transform="rotate(95 22.7 28.0)"/><ellipse cx="14.5" cy="37.7" rx="2.1" ry="1.5" fill="#3A434F" transform="rotate(113 14.5 37.7)"/><ellipse cx="13.4" cy="25.7" rx="2.7" ry="1.9" fill="#505B68" '
 'transform="rotate(79 13.4 25.7)"/><ellipse cx="26.5" cy="37.5" rx="2.1" ry="1.8" fill="#505B68" transform="rotate(0 26.5 37.5)"/><ellipse cx="29.9" cy="13.1" rx="1.7" ry="1.4" fill="#0C1015" '
 'transform="rotate(131 29.9 13.1)"/><ellipse cx="17.7" cy="7.5" rx="2.0" ry="1.6" fill="#3A434F" transform="rotate(5 17.7 7.5)"/><ellipse cx="7.7" cy="24.1" rx="1.7" ry="1.3" fill="#2A313A" '
 'transform="rotate(105 7.7 24.1)"/><ellipse cx="24.7" cy="24.9" rx="1.5" ry="1.2" fill="#0C1015" transform="rotate(40 24.7 24.9)"/><ellipse cx="10.3" cy="36.0" rx="1.6" ry="1.0" fill="#3A434F" '
 'transform="rotate(16 10.3 36.0)"/><ellipse cx="26.4" cy="33.9" rx="2.5" ry="1.8" fill="#505B68" transform="rotate(2 26.4 33.9)"/><ellipse cx="7.8" cy="32.3" rx="2.6" ry="2.1" fill="#0C1015" '
 'transform="rotate(154 7.8 32.3)"/><ellipse cx="36.0" cy="29.5" rx="1.6" ry="1.5" fill="#3A434F" transform="rotate(15 36.0 29.5)"/><ellipse cx="23.0" cy="19.0" rx="1.6" ry="1.0" fill="#3A434F" '
 'transform="rotate(3 23.0 19.0)"/><ellipse cx="25.6" cy="27.0" rx="1.5" ry="1.1" fill="#0C1015" transform="rotate(156 25.6 27.0)"/><ellipse cx="11.6" cy="15.9" rx="1.7" ry="1.0" fill="#0C1015" '
 'transform="rotate(137 11.6 15.9)"/><ellipse cx="6.2" cy="33.0" rx="2.4" ry="1.8" fill="#0C1015" transform="rotate(44 6.2 33.0)"/><ellipse cx="13.2" cy="9.4" rx="1.6" ry="1.0" fill="#505B68" '
 'transform="rotate(67 13.2 9.4)"/><ellipse cx="28.8" cy="14.5" rx="2.1" ry="1.6" fill="#505B68" transform="rotate(75 28.8 14.5)"/><ellipse cx="26.5" cy="36.9" rx="1.5" ry="1.4" fill="#3A434F" '
 'transform="rotate(43 26.5 36.9)"/><ellipse cx="14.3" cy="13.6" rx="2.4" ry="2.2" fill="#505B68" transform="rotate(49 14.3 13.6)"/><ellipse cx="34.2" cy="16.5" rx="1.6" ry="1.5" fill="#0C1015" '
 'transform="rotate(120 34.2 16.5)"/><ellipse cx="32.9" cy="28.3" rx="2.6" ry="1.9" fill="#2A313A" transform="rotate(146 32.9 28.3)"/><ellipse cx="34.3" cy="31.3" rx="1.8" ry="1.5" fill="#2A313A" '
 'transform="rotate(37 34.3 31.3)"/><ellipse cx="7.1" cy="9.6" rx="2.2" ry="1.4" fill="#2A313A" transform="rotate(7 7.1 9.6)"/><ellipse cx="7.0" cy="10.4" rx="2.2" ry="1.4" fill="#3A434F" '
 'transform="rotate(11 7.0 10.4)"/><ellipse cx="8.1" cy="24.9" rx="1.8" ry="1.6" fill="#3A434F" transform="rotate(98 8.1 24.9)"/></pattern>',
 '<pattern id="sludge" width="50" height="40" patternUnits="userSpaceOnUse"><rect width="50" height="40" fill="#5F4526"/><ellipse cx="10.1" cy="11.8" rx="1.4" ry="0.9" fill="#4B351B" '
 'transform="rotate(161 10.1 11.8)"/><ellipse cx="30.0" cy="19.4" rx="1.4" ry="1.3" fill="#745835" transform="rotate(75 30.0 19.4)"/><ellipse cx="18.1" cy="17.9" rx="1.2" ry="0.9" fill="#6A4E2C" '
 'transform="rotate(12 18.1 17.9)"/><ellipse cx="33.2" cy="16.3" rx="1.8" ry="1.7" fill="#3F2C15" transform="rotate(73 33.2 16.3)"/><ellipse cx="29.5" cy="6.9" rx="1.9" ry="1.5" fill="#4B351B" '
 'transform="rotate(88 29.5 6.9)"/><ellipse cx="23.8" cy="7.3" rx="2.2" ry="1.9" fill="#4B351B" transform="rotate(147 23.8 7.3)"/><ellipse cx="37.2" cy="10.8" rx="1.2" ry="0.8" fill="#4B351B" '
 'transform="rotate(1 37.2 10.8)"/><ellipse cx="19.2" cy="8.7" rx="2.5" ry="2.2" fill="#3F2C15" transform="rotate(151 19.2 8.7)"/><ellipse cx="19.2" cy="29.3" rx="1.7" ry="1.6" fill="#6A4E2C" '
 'transform="rotate(54 19.2 29.3)"/><ellipse cx="41.7" cy="12.5" rx="1.5" ry="1.4" fill="#4B351B" transform="rotate(125 41.7 12.5)"/><ellipse cx="35.9" cy="25.5" rx="2.6" ry="2.1" fill="#6A4E2C" '
 'transform="rotate(24 35.9 25.5)"/><ellipse cx="21.2" cy="17.0" rx="2.8" ry="1.8" fill="#4B351B" transform="rotate(95 21.2 17.0)"/><ellipse cx="13.8" cy="13.4" rx="2.8" ry="2.2" fill="#3F2C15" '
 'transform="rotate(161 13.8 13.4)"/><ellipse cx="14.9" cy="18.9" rx="2.2" ry="1.9" fill="#4B351B" transform="rotate(89 14.9 18.9)"/><ellipse cx="28.1" cy="20.6" rx="2.8" ry="2.1" fill="#6A4E2C" '
 'transform="rotate(43 28.1 20.6)"/><ellipse cx="23.6" cy="25.3" rx="1.7" ry="1.1" fill="#6A4E2C" transform="rotate(118 23.6 25.3)"/><ellipse cx="30.4" cy="25.5" rx="2.1" ry="1.5" fill="#745835" '
 'transform="rotate(39 30.4 25.5)"/><ellipse cx="43.0" cy="26.2" rx="2.3" ry="1.6" fill="#745835" transform="rotate(83 43.0 26.2)"/><ellipse cx="42.3" cy="13.2" rx="2.9" ry="2.8" fill="#745835" '
 'transform="rotate(168 42.3 13.2)"/><ellipse cx="9.9" cy="16.8" rx="3.0" ry="2.6" fill="#6A4E2C" transform="rotate(111 9.9 16.8)"/><ellipse cx="16.4" cy="9.1" rx="2.8" ry="2.0" fill="#3F2C15" '
 'transform="rotate(118 16.4 9.1)"/><ellipse cx="7.3" cy="17.2" rx="2.6" ry="2.2" fill="#6A4E2C" transform="rotate(118 7.3 17.2)"/><ellipse cx="6.8" cy="13.2" rx="2.5" ry="1.5" fill="#745835" '
 'transform="rotate(110 6.8 13.2)"/><ellipse cx="32.6" cy="22.4" rx="2.4" ry="2.1" fill="#745835" transform="rotate(46 32.6 22.4)"/><ellipse cx="30.4" cy="18.7" rx="1.8" ry="1.4" fill="#4B351B" '
 'transform="rotate(107 30.4 18.7)"/><ellipse cx="15.2" cy="17.2" rx="2.5" ry="1.6" fill="#3F2C15" transform="rotate(123 15.2 17.2)"/><ellipse cx="23.3" cy="23.4" rx="1.9" ry="1.6" fill="#745835" '
 'transform="rotate(167 23.3 23.4)"/><ellipse cx="18.5" cy="6.3" rx="2.7" ry="2.5" fill="#4B351B" transform="rotate(9 18.5 6.3)"/><ellipse cx="15.5" cy="12.1" rx="2.5" ry="2.3" fill="#745835" '
 'transform="rotate(132 15.5 12.1)"/><ellipse cx="19.2" cy="29.7" rx="2.0" ry="1.4" fill="#3F2C15" transform="rotate(131 19.2 29.7)"/><ellipse cx="6.6" cy="28.2" rx="1.9" ry="1.3" fill="#3F2C15" '
 'transform="rotate(53 6.6 28.2)"/><ellipse cx="43.6" cy="11.1" rx="2.1" ry="2.0" fill="#6A4E2C" transform="rotate(163 43.6 11.1)"/><ellipse cx="8.2" cy="13.7" rx="1.9" ry="1.2" fill="#3F2C15" '
 'transform="rotate(107 8.2 13.7)"/><ellipse cx="29.9" cy="24.9" rx="2.2" ry="1.4" fill="#6A4E2C" transform="rotate(102 29.9 24.9)"/></pattern>',
 '<pattern id="scum" width="50" height="24" patternUnits="userSpaceOnUse"><rect width="50" height="24" fill="#CDB27A"/><ellipse cx="41.7" cy="12.3" rx="1.8" ry="1.6" fill="#A98A50" '
 'transform="rotate(118 41.7 12.3)"/><ellipse cx="14.1" cy="7.6" rx="2.8" ry="2.5" fill="#B8985C" transform="rotate(120 14.1 7.6)"/><ellipse cx="30.4" cy="14.6" rx="2.9" ry="1.9" fill="#A98A50" '
 'transform="rotate(119 30.4 14.6)"/><ellipse cx="43.9" cy="15.1" rx="2.6" ry="2.2" fill="#A98A50" transform="rotate(90 43.9 15.1)"/><ellipse cx="35.8" cy="8.8" rx="2.7" ry="2.2" fill="#A98A50" '
 'transform="rotate(47 35.8 8.8)"/><ellipse cx="24.3" cy="15.7" rx="2.8" ry="2.1" fill="#D9C18B" transform="rotate(82 24.3 15.7)"/><ellipse cx="24.2" cy="11.1" rx="2.5" ry="2.1" fill="#D9C18B" '
 'transform="rotate(39 24.2 11.1)"/><ellipse cx="41.3" cy="16.3" rx="1.5" ry="1.3" fill="#D9C18B" transform="rotate(35 41.3 16.3)"/><ellipse cx="26.2" cy="10.1" rx="2.4" ry="2.0" fill="#B8985C" '
 'transform="rotate(18 26.2 10.1)"/><ellipse cx="30.9" cy="9.0" rx="1.6" ry="1.0" fill="#B8985C" transform="rotate(47 30.9 9.0)"/><ellipse cx="35.5" cy="10.2" rx="1.7" ry="1.5" fill="#B8985C" '
 'transform="rotate(156 35.5 10.2)"/><ellipse cx="39.9" cy="13.3" rx="2.8" ry="2.3" fill="#D9C18B" transform="rotate(50 39.9 13.3)"/><ellipse cx="24.8" cy="8.6" rx="1.5" ry="1.4" fill="#E2CC99" '
 'transform="rotate(142 24.8 8.6)"/><ellipse cx="10.5" cy="11.0" rx="2.9" ry="2.2" fill="#E2CC99" transform="rotate(123 10.5 11.0)"/><ellipse cx="23.7" cy="7.7" rx="2.3" ry="1.8" fill="#E2CC99" '
 'transform="rotate(41 23.7 7.7)"/><ellipse cx="37.9" cy="11.6" rx="2.4" ry="2.0" fill="#A98A50" transform="rotate(95 37.9 11.6)"/><ellipse cx="22.2" cy="18.0" rx="2.6" ry="1.7" fill="#D9C18B" '
 'transform="rotate(162 22.2 18.0)"/><ellipse cx="30.6" cy="6.2" rx="1.5" ry="1.3" fill="#D9C18B" transform="rotate(24 30.6 6.2)"/><ellipse cx="25.4" cy="11.8" rx="3.0" ry="1.8" fill="#A98A50" '
 'transform="rotate(160 25.4 11.8)"/><ellipse cx="10.8" cy="7.1" rx="2.6" ry="1.9" fill="#B8985C" transform="rotate(72 10.8 7.1)"/><ellipse cx="22.5" cy="11.1" rx="2.4" ry="2.1" fill="#D9C18B" '
 'transform="rotate(90 22.5 11.1)"/><ellipse cx="37.5" cy="10.8" rx="2.3" ry="1.6" fill="#D9C18B" transform="rotate(52 37.5 10.8)"/><ellipse cx="30.9" cy="15.5" rx="2.0" ry="1.4" fill="#D9C18B" '
 'transform="rotate(32 30.9 15.5)"/><ellipse cx="28.3" cy="13.6" rx="2.8" ry="1.7" fill="#A98A50" transform="rotate(139 28.3 13.6)"/><ellipse cx="27.8" cy="10.8" rx="1.6" ry="1.0" fill="#A98A50" '
 'transform="rotate(155 27.8 10.8)"/><ellipse cx="35.1" cy="6.7" rx="2.3" ry="1.8" fill="#A98A50" transform="rotate(157 35.1 6.7)"/></pattern>',
 '<pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#DDE4EA"/><path d="M0 4H8M4 0V8" stroke="#7E8A98" stroke-width="1.6"/></pattern>',
 '<linearGradient id="woodV"><stop offset="0" stop-color="#5B452A"/><stop offset=".28" stop-color="#A98B61"/><stop offset=".62" stop-color="#836640"/><stop offset="1" '
 'stop-color="#4B381F"/></linearGradient>',
 '<linearGradient id="woodH" x2="0" y2="1"><stop offset="0" stop-color="#5B452A"/><stop offset=".28" stop-color="#A98B61"/><stop offset=".62" stop-color="#836640"/><stop offset="1" '
 'stop-color="#4B381F"/></linearGradient>',
 '<radialGradient id="woodR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#A98B61"/><stop offset=".6" stop-color="#836640"/><stop offset="1" stop-color="#4B381F"/></radialGradient>',
 '<linearGradient id="heaterV"><stop offset="0" stop-color="#C9C3BC"/><stop offset=".28" stop-color="#FFFFFF"/><stop offset=".62" stop-color="#EFEBE6"/><stop offset="1" '
 'stop-color="#B3ACA4"/></linearGradient>',
 '<linearGradient id="heaterH" x2="0" y2="1"><stop offset="0" stop-color="#C9C3BC"/><stop offset=".28" stop-color="#FFFFFF"/><stop offset=".62" stop-color="#EFEBE6"/><stop offset="1" '
 'stop-color="#B3ACA4"/></linearGradient>',
 '<radialGradient id="heaterR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#EFEBE6"/><stop offset="1" stop-color="#B3ACA4"/></radialGradient>',
 '<linearGradient id="amberV"><stop offset="0" stop-color="#D9A93C"/><stop offset=".28" stop-color="#FFF0BF"/><stop offset=".62" stop-color="#F6D478"/><stop offset="1" '
 'stop-color="#C9962A"/></linearGradient>',
 '<linearGradient id="amberH" x2="0" y2="1"><stop offset="0" stop-color="#D9A93C"/><stop offset=".28" stop-color="#FFF0BF"/><stop offset=".62" stop-color="#F6D478"/><stop offset="1" '
 'stop-color="#C9962A"/></linearGradient>',
 '<radialGradient id="amberR" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFF0BF"/><stop offset=".6" stop-color="#F6D478"/><stop offset="1" stop-color="#C9962A"/></radialGradient>',
 '<linearGradient id="watl" x2="0" y2="1"><stop offset="0" stop-color="#D3EDFB"/><stop offset="1" stop-color="#9FD1EE"/></linearGradient>',
 '<linearGradient id="rustV"><stop offset="0" stop-color="#6E2A08"/><stop offset=".28" stop-color="#E98A4F"/><stop offset=".62" stop-color="#B8480F"/><stop offset="1" '
 'stop-color="#571F04"/></linearGradient>',
 '<linearGradient id="rustH" x2="0" y2="1"><stop offset="0" stop-color="#6E2A08"/><stop offset=".28" stop-color="#E98A4F"/><stop offset=".62" stop-color="#B8480F"/><stop offset="1" '
 'stop-color="#571F04"/></linearGradient>',
 '<linearGradient id="slimeV"><stop offset="0" stop-color="#4F7A12"/><stop offset=".28" stop-color="#C9EB87"/><stop offset=".62" stop-color="#86B92E"/><stop offset="1" '
 'stop-color="#3D610B"/></linearGradient>',
 '<linearGradient id="slimeH" x2="0" y2="1"><stop offset="0" stop-color="#4F7A12"/><stop offset=".28" stop-color="#C9EB87"/><stop offset=".62" stop-color="#86B92E"/><stop offset="1" '
 'stop-color="#3D610B"/></linearGradient>',
 '<linearGradient id="lawnbV"><stop offset="0" stop-color="#A9D46F"/><stop offset=".28" stop-color="#D9F0AE"/><stop offset=".62" stop-color="#B9DE82"/><stop offset="1" '
 'stop-color="#93C055"/></linearGradient>',
 '<linearGradient id="lawnbH" x2="0" y2="1"><stop offset="0" stop-color="#A9D46F"/><stop offset=".28" stop-color="#D9F0AE"/><stop offset=".62" stop-color="#B9DE82"/><stop offset="1" '
 'stop-color="#93C055"/></linearGradient>',
 '<linearGradient id="lawn" x2="0" y2="1"><stop offset="0" stop-color="#CFE8A4"/><stop offset="1" stop-color="#A3CE6C"/></linearGradient>',
 '<pattern id="salt" width="52" height="54" patternUnits="userSpaceOnUse"><rect width="52" height="54" fill="#C9D5DF"/><rect x="1.7" y="2.6" width="7.5" height="6.5" rx="2.4" fill="#F4F8FB" '
 'stroke="#A9B8C6" stroke-width=".8" transform="rotate(25 5 5)"/><rect x="2.9" y="10.2" width="7.5" height="6.5" rx="2.4" fill="#FFFFFF" stroke="#A9B8C6" stroke-width=".8" transform="rotate(25 5 '
 '14)"/><rect x="1.8" y="19.7" width="7.5" height="6.5" rx="2.4" fill="#E6EDF3" stroke="#A9B8C6" stroke-width=".8" transform="rotate(25 5 23)"/><rect x="2.6" y="29.6" width="7.5" height="6.5" '
 'rx="2.4" fill="#F4F8FB" stroke="#A9B8C6" stroke-width=".8" transform="rotate(-16 5 32)"/><rect x="1.7" y="37.5" width="7.5" height="6.5" rx="2.4" fill="#E6EDF3" stroke="#A9B8C6" stroke-width=".8" '
 'transform="rotate(14 5 41)"/><rect x="3.2" y="48.0" width="7.5" height="6.5" rx="2.4" fill="#FFFFFF" stroke="#A9B8C6" stroke-width=".8" transform="rotate(-15 5 50)"/><rect x="13.3" y="2.8" '
 'width="7.5" height="6.5" rx="2.4" fill="#F4F8FB" stroke="#A9B8C6" stroke-width=".8" transform="rotate(-32 15 5)"/><rect x="13.5" y="10.8" width="7.5" height="6.5" rx="2.4" fill="#E6EDF3" '
 'stroke="#A9B8C6" stroke-width=".8" transform="rotate(14 15 14)"/><rect x="13.1" y="21.8" width="7.5" height="6.5" rx="2.4" fill="#F4F8FB" stroke="#A9B8C6" stroke-width=".8" transform="rotate(21 15 '
 '23)"/><rect x="13.9" y="28.4" width="7.5" height="6.5" rx="2.4" fill="#F4F8FB" stroke="#A9B8C6" stroke-width=".8" transform="rotate(-23 15 32)"/><rect x="11.1" y="38.5" width="7.5" height="6.5" '
 'rx="2.4" fill="#F4F8FB" stroke="#A9B8C6" stroke-width=".8" transform="rotate(20 15 41)"/><rect x="13.3" y="48.6" width="7.5" height="6.5" rx="2.4" fill="#F4F8FB" stroke="#A9B8C6" stroke-width=".8" '
 'transform="rotate(29 15 50)"/><rect x="23.5" y="2.7" width="7.5" height="6.5" rx="2.4" fill="#E6EDF3" stroke="#A9B8C6" stroke-width=".8" transform="rotate(17 25 5)"/><rect x="22.8" y="12.7" '
 'width="7.5" height="6.5" rx="2.4" fill="#E6EDF3" stroke="#A9B8C6" stroke-width=".8" transform="rotate(-32 25 14)"/><rect x="23.6" y="22.0" width="7.5" height="6.5" rx="2.4" fill="#E6EDF3" '
 'stroke="#A9B8C6" stroke-width=".8" transform="rotate(-15 25 23)"/><rect x="23.1" y="29.0" width="7.5" height="6.5" rx="2.4" fill="#E6EDF3" stroke="#A9B8C6" stroke-width=".8" transform="rotate(-22 '
 '25 32)"/><rect x="23.1" y="37.6" width="7.5" height="6.5" rx="2.4" fill="#E6EDF3" stroke="#A9B8C6" stroke-width=".8" transform="rotate(-1 25 41)"/><rect x="21.9" y="46.2" width="7.5" height="6.5" '
 'rx="2.4" fill="#E6EDF3" stroke="#A9B8C6" stroke-width=".8" transform="rotate(26 25 50)"/><rect x="31.3" y="3.4" width="7.5" height="6.5" rx="2.4" fill="#F4F8FB" stroke="#A9B8C6" stroke-width=".8" '
 'transform="rotate(-16 35 5)"/><rect x="31.1" y="11.3" width="7.5" height="6.5" rx="2.4" fill="#F4F8FB" stroke="#A9B8C6" stroke-width=".8" transform="rotate(-20 35 14)"/><rect x="31.1" y="20.8" '
 'width="7.5" height="6.5" rx="2.4" fill="#FFFFFF" stroke="#A9B8C6" stroke-width=".8" transform="rotate(13 35 23)"/><rect x="33.2" y="29.0" width="7.5" height="6.5" rx="2.4" fill="#F4F8FB" '
 'stroke="#A9B8C6" stroke-width=".8" transform="rotate(29 35 32)"/><rect x="31.7" y="37.1" width="7.5" height="6.5" rx="2.4" fill="#FFFFFF" stroke="#A9B8C6" stroke-width=".8" transform="rotate(-26 '
 '35 41)"/><rect x="31.3" y="47.6" width="7.5" height="6.5" rx="2.4" fill="#FFFFFF" stroke="#A9B8C6" stroke-width=".8" transform="rotate(17 35 50)"/><rect x="41.9" y="1.8" width="7.5" height="6.5" '
 'rx="2.4" fill="#E6EDF3" stroke="#A9B8C6" stroke-width=".8" transform="rotate(-30 45 5)"/><rect x="43.9" y="11.0" width="7.5" height="6.5" rx="2.4" fill="#F4F8FB" stroke="#A9B8C6" stroke-width=".8" '
 'transform="rotate(-18 45 14)"/><rect x="43.7" y="20.1" width="7.5" height="6.5" rx="2.4" fill="#F4F8FB" stroke="#A9B8C6" stroke-width=".8" transform="rotate(31 45 23)"/><rect x="42.2" y="30.6" '
 'width="7.5" height="6.5" rx="2.4" fill="#E6EDF3" stroke="#A9B8C6" stroke-width=".8" transform="rotate(-22 45 32)"/><rect x="42.9" y="39.8" width="7.5" height="6.5" rx="2.4" fill="#E6EDF3" '
 'stroke="#A9B8C6" stroke-width=".8" transform="rotate(-1 45 41)"/><rect x="42.3" y="48.2" width="7.5" height="6.5" rx="2.4" fill="#FFFFFF" stroke="#A9B8C6" stroke-width=".8" transform="rotate(3 45 '
 '50)"/></pattern>',
 '<pattern id="anion" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#2D5F8C"/><ellipse cx="3.7" cy="3.5" rx="3.5" ry="3.1" fill="#5E9ACB"/><ellipse '
 'cx="12.1" cy="3.6" rx="3.1" ry="3.1" fill="#7DB4E0"/><ellipse cx="19.4" cy="3.9" rx="3.9" ry="3.1" fill="#A6CDEC"/><ellipse cx="29.1" cy="3.9" rx="3.9" ry="3.1" fill="#A6CDEC"/><ellipse cx="36.4" '
 'cy="4.6" rx="3.6" ry="3.5" fill="#5E9ACB"/><ellipse cx="4.7" cy="11.5" rx="3.7" ry="3.1" fill="#A6CDEC"/><ellipse cx="12.6" cy="11.3" rx="3.4" ry="2.8" fill="#7DB4E0"/><ellipse cx="19.5" cy="13.0" '
 'rx="3.3" ry="2.7" fill="#7DB4E0"/><ellipse cx="29.2" cy="12.0" rx="3.4" ry="2.8" fill="#7DB4E0"/><ellipse cx="36.4" cy="11.0" rx="3.6" ry="3.2" fill="#7DB4E0"/><ellipse cx="5.0" cy="18.9" rx="3.8" '
 'ry="3.2" fill="#7DB4E0"/><ellipse cx="12.2" cy="20.8" rx="3.1" ry="2.6" fill="#7DB4E0"/><ellipse cx="20.9" cy="19.9" rx="3.4" ry="2.8" fill="#5E9ACB"/><ellipse cx="27.1" cy="20.2" rx="3.9" '
 'ry="3.5" fill="#7DB4E0"/><ellipse cx="35.6" cy="18.9" rx="3.1" ry="3.1" fill="#7DB4E0"/><ellipse cx="4.4" cy="27.3" rx="3.6" ry="2.8" fill="#A6CDEC"/><ellipse cx="11.7" cy="28.3" rx="3.4" ry="2.7" '
 'fill="#7DB4E0"/><ellipse cx="20.1" cy="27.0" rx="3.7" ry="3.0" fill="#A6CDEC"/><ellipse cx="27.2" cy="28.1" rx="3.6" ry="3.4" fill="#A6CDEC"/><ellipse cx="35.8" cy="27.5" rx="3.7" ry="3.1" '
 'fill="#7DB4E0"/><ellipse cx="4.2" cy="35.7" rx="3.3" ry="2.9" fill="#A6CDEC"/><ellipse cx="11.7" cy="35.8" rx="3.6" ry="3.6" fill="#A6CDEC"/><ellipse cx="19.8" cy="36.2" rx="3.8" ry="3.3" '
 'fill="#A6CDEC"/><ellipse cx="27.2" cy="34.8" rx="3.5" ry="3.1" fill="#5E9ACB"/><ellipse cx="35.8" cy="36.2" rx="3.7" ry="3.7" fill="#5E9ACB"/></pattern>',
 '<pattern id="rustm" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#4A2410"/><ellipse cx="3.7" cy="3.5" rx="3.5" ry="3.1" fill="#6E3817"/><ellipse '
 'cx="12.1" cy="3.6" rx="3.1" ry="3.1" fill="#8A4A22"/><ellipse cx="19.4" cy="3.9" rx="3.9" ry="3.1" fill="#A6602F"/><ellipse cx="29.1" cy="3.9" rx="3.9" ry="3.1" fill="#A6602F"/><ellipse cx="36.4" '
 'cy="4.6" rx="3.6" ry="3.5" fill="#6E3817"/><ellipse cx="4.7" cy="11.5" rx="3.7" ry="3.1" fill="#A6602F"/><ellipse cx="12.6" cy="11.3" rx="3.4" ry="2.8" fill="#8A4A22"/><ellipse cx="19.5" cy="13.0" '
 'rx="3.3" ry="2.7" fill="#8A4A22"/><ellipse cx="29.2" cy="12.0" rx="3.4" ry="2.8" fill="#8A4A22"/><ellipse cx="36.4" cy="11.0" rx="3.6" ry="3.2" fill="#8A4A22"/><ellipse cx="5.0" cy="18.9" rx="3.8" '
 'ry="3.2" fill="#8A4A22"/><ellipse cx="12.2" cy="20.8" rx="3.1" ry="2.6" fill="#8A4A22"/><ellipse cx="20.9" cy="19.9" rx="3.4" ry="2.8" fill="#6E3817"/><ellipse cx="27.1" cy="20.2" rx="3.9" '
 'ry="3.5" fill="#8A4A22"/><ellipse cx="35.6" cy="18.9" rx="3.1" ry="3.1" fill="#8A4A22"/><ellipse cx="4.4" cy="27.3" rx="3.6" ry="2.8" fill="#A6602F"/><ellipse cx="11.7" cy="28.3" rx="3.4" ry="2.7" '
 'fill="#8A4A22"/><ellipse cx="20.1" cy="27.0" rx="3.7" ry="3.0" fill="#A6602F"/><ellipse cx="27.2" cy="28.1" rx="3.6" ry="3.4" fill="#A6602F"/><ellipse cx="35.8" cy="27.5" rx="3.7" ry="3.1" '
 'fill="#8A4A22"/><ellipse cx="4.2" cy="35.7" rx="3.3" ry="2.9" fill="#A6602F"/><ellipse cx="11.7" cy="35.8" rx="3.6" ry="3.6" fill="#A6602F"/><ellipse cx="19.8" cy="36.2" rx="3.8" ry="3.3" '
 'fill="#A6602F"/><ellipse cx="27.2" cy="34.8" rx="3.5" ry="3.1" fill="#6E3817"/><ellipse cx="35.8" cy="36.2" rx="3.7" ry="3.7" fill="#6E3817"/></pattern>']
