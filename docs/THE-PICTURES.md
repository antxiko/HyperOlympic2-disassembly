# What the cartridge draws

Under each picture is where it comes from and what is on it.

![The title screen, with the logo assembled by the pantalla_del_menu script and the four menu lines. Whichever you pick leaves a number from 1 to 4 in 0xE01B, and from that come the number of players and the controller](imagenes/titulo.png)

*The title screen, with the logo assembled by the <code>pantalla_del_menu</code> script and the four menu lines. Whichever you pick leaves a number from 1 to 4 in 0xE01B, and from that come the number of players and the controller*

![Event 1, the 110 hurdles, with the 12 SEC 93 record and the label's typo in plain sight. It is an ordinary race plus the jump at 0x5A1B: ten frames of pose 13 and a comparison of columns at the end](imagenes/prueba1-110vallas.png)

*Event 1, the 110 hurdles, with the 12 SEC 93 record and the label's typo in plain sight. It is an ordinary race plus the jump at 0x5A1B: ten frames of pose 13 and a comparison of columns at the end*

![Event 2, the javelin throw, with 96 M 72. The run-up is the very routine used by the hurdles; the flight comes out of the only real piece of arithmetic in the cartridge, and the pattern uploaded changes with the angle](imagenes/prueba2-jabalina.png)

*Event 2, the javelin throw, with 96 M 72. The run-up is the very routine used by the hurdles; the flight comes out of the only real piece of arithmetic in the cartridge, and the pattern uploaded changes with the angle*

![Event 3, the high jump, with 02 M 36. The motor (0x6A2C) is the one that span the hammer in the previous cartridge: wind up, mark the angle with the button and let go](imagenes/prueba3-altura.png)

*Event 3, the high jump, with 02 M 36. The motor (0x6A2C) is the one that span the hammer in the previous cartridge: wind up, mark the angle with the button and let go*

![Event 4, the 1500 metres, with 03 min 31. It reuses the 110 hurdles' scenery list and scoreboard whole, and only the label on the board changes](imagenes/prueba4-1500m.png)

*Event 4, the 1500 metres, with 03 min 31. It reuses the 110 hurdles' scenery list and scoreboard whole, and only the label on the board changes*

![The 51 glyphs of the font, drawn straight from the ROM by tools/graficos.py. You can see at a glance what the listing claims: there is no X and no Z, and the Q sits at the end, outside the alphabet. They are byte for byte the same 408 bytes as in the previous cartridge](imagenes/fuente.png)

*The 51 glyphs of the font, drawn straight from the ROM by <code>tools/graficos.py</code>. You can see at a glance what the listing claims: there is no X and no Z, and the Q sits at the end, outside the alphabet. They are byte for byte the same 408 bytes as in the previous cartridge*
