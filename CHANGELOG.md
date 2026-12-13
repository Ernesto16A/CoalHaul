# Coal Haul changelog

Version numbers: every push to git adds 1 to the last number (0.1.0 → 0.1.1 → … → 0.1.10 → 0.1.100). The middle number changes only when we decide on a big step. 1.0.0 is the first release.

Saves remember the version they were made with. In multiplayer, players must be on the same version: a player on another version is turned away and asked to reload the page.

## 0.1.59 · 13 Dec 2026
- **Sulfur at the refinery.** A new Sulfur switch in the refinery's window (off at first, so nothing changes until you switch it on): 1 L of crude oil makes 1 L of sulfur, sharing the refinery's 4 L a second with fuel and bitumen. A fourth tap, SULFUR, fills fuel tankers with it. Sulfur rides in fuel tanks only, never mixes, and is never burnt as fuel.
- **The powder mill**, a new yard in the Yards list (as many as you like; it needs to touch a power plant). Seen from its gate: tip coal onto its grate on the right (€10 a ton), bring sulfur by hose to its SULFUR IN tap on the left, and switched on it mills 1 t of gunpowder a second from 1 t of coal and 100 L of sulfur. Gunpowder comes out of the pipe on its left side into dump trucks, bulk trailers and bulk containers.
- **Gunpowder** is a new bulk cargo: dark grey, counted on the dashboard, dumped with G.
- The refinery's four taps stand a little closer together to fit the new one.

## 0.1.58 · 13 Dec 2026
- **A bear comes at night** (with Survival needs on). One a night: at 21:00 it walks in from the map edge nearest you and goes after the nearest player who is outside. On foot it takes half a heart a second while it touches you. Inside a building or a vehicle you are safe, but it shoves any vehicle it walks into and takes 1% of its health a second. At 06:00, if it is still alive, it walks back out.
- **Kill it with the chainsaw:** hold the saw and keep the button down on the bear. 10 seconds of sawing in total kill it (every player's sawing counts), using about a third of a litre of fuel. A red bar over it shows what is left.
- **Meat.** A dead bear leaves 4 pieces of raw meat. Hold one and click a free spot to eat it: raw meat fills an eighth of the food bar.
- **The cooker.** Every power plant's building now has a cooker against its back wall. While the plant gives power (switched on, with coal and water), click it with raw meat in your hands to cook it, at once and for free. Cooked meat fills a quarter of the food bar, and the shop sells it for €15.
- **Broken-down vehicles limp.** At 0% health a vehicle no longer stops dead: it crawls along at 5 km/h at most, so you can drive it home to repair it (towing still works).
- **The chainsaw in your hands** now turns with you: you hold it by its body with the bar pointing ahead, whichever way you face (before, facing west you held it by the chain).

## 0.1.57 · 12 Dec 2026
- **Health, thirst and food** (Settings › General › Survival, on by default, each player's own). A new box beside the cash and clock shows 10 hearts, 10 droplets and 10 burgers. Thirst and food each run out over 3 game days. With either one empty you lose half a heart every game hour; with both at least ¾ full you get half a heart back every game hour.
- **Dying.** At 0 hearts, what you held drops where you were, and you come back at the building of the bed you last slept in (or your garage house's door) with half health, half water and half food. No cash is lost.
- **Plastic.** The oil refinery makes plastic exactly like rubber blocks: order it at the desk, 0.1 L of crude oil each, into the crates on its output slots (each panel now picks Rubber block, Plastic or Off).
- **Bottles.** Make one in the factory from 1 plastic, or buy one empty in the shop for €5. It holds 1 L of water. Fill it by clicking a water tap with it in your hand (your garage house's tap, on the water bill, or a fountain's tap). Or put it down and click it with a hose's end: a tap's hose, or a water pump's OUT hose while the pump is on. Only water goes in. Click a free spot while holding it to drink: each sip is ¼ L and fills a quarter of the thirst bar.
- **Fix:** the factory forgot orders for its newer products (engines, turbos, gearboxes, beds) when a game was loaded, and didn't share them in multiplayer. It keeps them now.

## 0.1.56 · 11 Dec 2026
- **Beds.** Buy a bed in the shop (€150, it appears on the NEW PURCHASES pad) or make one in the factory from 2 pallets of planks. It takes 2 squares, you carry it with both hands, and R or a middle-click turns it; it fits on a flatbed like a barrier. It goes down only on the floor of a room inside a building (your garage house, a mine, the factory…), not outdoors or in the shop.
- **Sleeping.** At night, click a bed to get into it. When every player is in bed, the night is skipped and it is 06:00 the next morning (only the clock jumps; mines and factories don't catch up). By day it says "You can only sleep at night". The bed you last slept in is your respawn point, for later.
- **Fatigue simulation** (Settings › General › Driving, on by default, each player's own). You can get into the dump truck and the semi, but they only drive if you went to bed last night, and never at night (21:00–06:00); getting into a bed counts even if the night isn't skipped. Day 1 is free. The crane truck and the container carrier still drive, but their crane and arm only work under the same rule.

## 0.1.55 · 10 Dec 2026
- **Engines are parts now, like fuel tanks.** There are five sizes, XS to XL, each with more pull and speed but thirstier. Buy them in Shop › Vehicles › Upgrades (€40 to €800) and fit them at the control pad in your garage house from one lying in the house; the old engine goes to the floor. Each vehicle takes up to a certain size (ATV and forklift M; car, pickup, mini-bus and paver L; trucks, crane truck and tractors XL). New vehicles come with an XS engine; there is no engine choice when buying any more.
- **Turbos.** S, M and L (€150 to €500) add pull and speed on top of the engine. Only the dump truck, semi, crane truck and tractors take one, and a turbo needs a big enough engine: S needs at least M, M needs L, L needs XL.
- **Gearboxes.** S, M and L (€60 to €400): every vehicle starts with S; M adds a gear and shifts quicker, L adds two gears and shifts quicker still. The paver takes up to M; the forklift and the container carrier keep theirs.
- **Made in the factory.** All 11 engines, turbos and gearboxes can be made from iron, steel, copper and brass ingots. The factory's input slots now take brass ingots.
- Selling a vehicle gives half the price of its engine, turbo and gearbox back. The tractors now feel their engine when pulling a load. The container carrier keeps its one engine, so it still drives 10 / 5 km/h.
- Older saves: Standard, Strong and Powerful engines become S, M and L, and every vehicle gets an S gearbox, so nothing drives differently.

## 0.1.54 · 9 Dec 2026
- **Zinc mine.** A new card in the Yards list: a mine like the copper mine that digs zinc ore (paid €14 a ton). It starts as a construction site (coal, rock, gravel and planks, like the copper mine), needs power from a plant touching it and water, and loads from its pipe behind the building. Build as many as you like; `/tp zincmine` takes you there.
- **Brass ingots at the foundry.** The foundry's grate now takes zinc ore. A new product, the brass ingot (worth €12), is made from 0.1 t of copper scrap and 0.1 t of zinc ore. The scrapper turns brass back into copper scrap.
- **Copper scrap has its own storage at the foundry.** It no longer goes into the copper ore storage, so it is used for brass, not copper ingots. Copper scrap already in a saved foundry stays there as copper ore.
- **Towns have a zinc mine.** Line town, Grid town and Village each start with a zinc mine site in the oil block, under its power plant. The oil block's road ring is one row bigger, with a short street under the oil pump. In Line town the garage now stands just east of the oil block. Towns you already saved don't change.

## 0.1.53 · 8 Dec 2026
- **Grader box: make your own dirt roads.** A new trailer in the shop (Trailers → Grader box, €450) that only a tractor can tow. Press X while stopped: its blade drops and its wings slide out (it gets wider and the tractor crawls). Pull it over grass and every chunk its blade crosses becomes a dirt road, joined to the road you came from, so straights, bends and junctions form by themselves. It's free: it only takes time and twice the fuel while grading. X again folds it up for the trip home. On a touch screen the R button turns into "X mode". New story goal at the end of chapter 7: grade 5 chunks of dirt road.
- **Towns start on gravel roads.** Line town, Grid town and Village now have gravel streets; asphalt comes from the asphalt plant and the paver. Towns you already saved keep their asphalt.
- **Bulk is tipped out of the back.** To unload coal, rock, ore, sand, gravel or asphalt at a grate or pad, back up so the back of the bed is over it. While it tips, the load slides to the back and pours out behind. G now tips the load out over a few seconds too (nothing is left on the ground).
- **Loading only under the spout.** A pipe fills a bed only when its spout is over the bed, not over the cab, and the heap builds up under the spout.
- **Filling the paver.** Back a pickup, a dump truck or a trailer carrying gravel or asphalt up to a paver in work mode and hold Space: the load is tipped into its hopper. Containers can't fill the paver.
- **Containers into trucks.** A bulk container hanging on a crane over a truck's bed or a bulk trailer drops its load in when you hold Space. Under a pipe, a hanging container only loads; and a truck under a hanging container gets nothing from that pipe.
- **Log carriers look like log carriers.** Every log bed, log trailer and log container is now an open timber frame with cross bars and tall stakes, and every bulk carrier is a tipper box with ribs and a tailgate, so the two are easy to tell apart.
- **Pick each container with V.** The bar at the top shows your rig from the side: the truck with its cab and bed, and every container on a flatbed as its own block. V now steps through the truck, the containers on it, each trailer and the containers on it; Space and G work only the one you picked. Picking the truck or trailer still works all its containers together.
- New self-checks: the grader box with both tractors, gravel in every town, loading under the spout, tipping at a grate, G tipping, feeding the paver, containers dropping into a truck and the pipe rule, the log frame, and picking containers with V.

## 0.1.52 · 6 Dec 2026
- **Finances.** The garage house has a new FINANCES pad in the corner opposite CONTROL. Take a loan there in steps of €50 (or €500), up to €5,000, with no interest, and pay it back €50 at a time or all at once. The water bill is paid here now too. While you owe money (a loan or the water bill), every factory's and foundry's gate stays shut for you; once it's all paid they open again. The pad's lamp turns red while you have debts.
- **The shop is sorted differently.** Vehicles now has three more tabs: **Attachments** (forks, claws, grabs, cables), **Containers** (every container in every size) and **Upgrades** (fuel tanks and the hitch). The Items tab keeps the loose things: hoses, pump, cones, signs, barriers, crates, canisters, pallets, the chainsaw and saplings.
- **Seed bags.** Bags of saplings now look like paper cement bags with a sapling on the label and the number of saplings left printed on it. Other seeds will use the same bag later.
- **Pins go away when you reach them,** on foot or driving, and the others are numbered again (the GPS moves on to the next one). A pin you set right where you stand stays until you have walked away and come back.
- **Fixed: the floor inside buildings could vanish** and show the roof instead (with doubled labels), after the browser dropped the game's stored pictures, for example when the tab was in the background. Floors, ground, shadows and icons are now painted again when that happens.
- New self-checks: reaching pins, a wiped floor being repainted, the seed bag's count, the shop's new tabs, and the finances (loan limits, gates shut while you owe, open after paying).

## 0.1.51 · 4 Dec 2026
- **Three kinds of road: asphalt, gravel and dirt.** The Roads list on the map has a switch for the kind, and every piece is laid in the kind picked (still free). Lay the same piece on a road in another kind to change that tile. Gravel roads slow you to 85% of your top speed and use 1.25 times the fuel; dirt roads 70% and 1.5 times; both dirty your vehicle faster, and the dial says "Gravel road" or "Dirt road". Only asphalt has kerbs and markings, and the GPS keeps to asphalt. Gravel and dirt roads have two lanes with wheel tracks; dirt looks like a building site's tracks. The minimap and big map show each kind in its own colour. Old saves keep their roads as asphalt.
- **The paver.** A new vehicle in the shop (Vehicles → Road works, from €2,400) with a 25 t hopper. X switches it between transport mode (folded in, full speed) and work mode (the hopper slides out in front and opens up, the screed slides out wide at the back, and it crawls). Only in work mode does it take a load or pave: drive it along a road and every tile it crosses takes 5 t. Gravel (from the crusher's pipe) turns dirt into gravel; asphalt (from the asphalt plant's pipe) turns dirt and gravel into asphalt.
- **Asphalt plant.** A new building in the Yards list: a 3 x 3 yard like the crusher's. Its site needs 50 t each of coal, rock and gravel and 12 logs. Unload gravel on its grate (€16 a ton) and bring bitumen from the refinery by hose to its bitumen tap. Switched on and powered, it mixes 1 t of asphalt a second from 1 t of gravel and 50 L of bitumen, burning 1 t of the plant's coal, and its pipe on the back wall loads asphalt into dump trucks, bulk trailers, bulk containers and the paver. Asphalt is a new bulk cargo.
- **Story chapter 7, Roads:** buy a paver, pave 5 tiles with gravel, build an asphalt plant, pave a tile with asphalt.
- **Container carrier keys.** X now switches work and transport mode (it was C). C changes the arm's size (small, medium, large), and Q / E slide the arm back and forward along the frame, with or without a container, so you can pick one up or set it down off the carrier's middle. On a touch screen the buttons follow.
- **Bulk loads lie against the front of the bed:** they empty from the back as they are unloaded, the way they are tipped out, instead of shrinking towards the middle.
- **Town presets get an oil block:** a third power plant with the oil refinery, the asphalt plant and the oil pump round it, in a ring of road.
- New self-checks: road kinds, the paver (modes, paving, loading), the asphalt plant, the carrier's arm sliding, and the town presets with 20 buildings.

## 0.1.50 · 4 Dec 2026
- **Oil refinery.** A new building in the Yards list: a 3 x 3 yard like the factory's. Its site needs 50 t each of coal, rock and gravel and 10 pallets of planks. Three taps stand against the building on your right as you drive in: crude oil in (nearest the gate), fuel out and bitumen out. Put a hose on the crude oil tap and click a fuel tank carrying crude oil to fill the refinery's tank.
- **Refining.** Switched on, with a power plant touching it and water in the tank container by its gate, it turns 4 L of crude oil a second into fuel and bitumen (1 L of either from 1 L of crude oil). Every litre burns 1 t of the plant's coal and 1 L of water. Its window has a switch for fuel and one for bitumen. The fuel and bitumen taps fill fuel tanks. Bitumen travels in fuel tanks like crude oil, never mixed, and never refuels anything.
- **Rubber blocks.** Ordered at the refinery's desk and made one a second from 0.1 L of crude oil each (0.1 t of coal, 1 L of water), into crates on pallets on its output slots on your left as you drive in. A rubber block sells for €3.
- **Free fuel works now.** With an oil pump and an oil refinery both fully built, fuel is free at your own station and for the players on its list.
- **Fixes.** The oil pump's tap connects again to a fuel tank already holding crude oil. A Yards card only reuses a demolished building of its own kind (the crusher card could pick up a demolished scrapper).

## 0.1.49 · 4 Dec 2026
- **Oil pump.** A new building in the Yards list, built like the fountain: a 3 x 2 yard with two gates, a pump house with a pumpjack, two tanks and taps (the second an upgrade) and a faster pump to buy. Its site needs 50 t each of coal, rock and gravel. Switched on, with a power plant touching it and water in the tank container by its gate, it pumps crude oil (2 L a second per tank), burning the plant's coal and 1 L of water per litre. Its taps fill fuel tanks (fuel trailers, fuel beds, fuel tank containers) with crude oil. Crude oil never refuels anything and nothing pays for it yet: it is for the oil refinery to come.
- **Fuel stations have owners.** A station belongs to whoever placed it (the host owns the ones nobody placed). Fuel costs €2.50 a litre, and at another player's station that money now goes to its owner. Once an oil pump and an oil refinery both stand fully built on the map, fuel is free at your own station and for the players its owner lists in the station's window. The window and the pump's price board show the price for you.
- **No cap on the water bill.** The garage tap no longer shuts at €150. Instead, while your bill is unpaid, every factory and foundry puts a barrier on its gates for you, until you pay at your garage.
- **Pump arrow.** Holding a water pump, the ghost where it goes down shows an arrow the way it will pump.
- **Seats while driving.** Hovering over the vehicle you drive no longer shows you in your seat while it moves, like its seats.

## 0.1.48 · 3 Dec 2026
- **Town presets.** New game first asks where you start: **Line town**, **Grid town**, **Village**, or **Build your own** (the empty map, as before). A town comes with its roads laid and every building set down as a construction site, as if built from the Yards card; the host's garage stands ready. Joining players still get their garage at a random free place.
- **Every yard that needs power touches a power plant.** Each town has two: the main plant in the middle of a block of the quarry, crusher, iron mine, scrapper, copper mine, foundry and factory, its gate on its own road; the second with the sawmill, the fountain and the lumberyard (which needs no power yet). The coal mine stands across the road from the main plant's gate.
- `tools/check.py` starts each town and checks every building stands, every powered yard touches a plant, every gate has a road and the roads are all joined.

## 0.1.47 · 3 Dec 2026
- **Vehicles drive under the container carrier.** Only its legs stand on the ground now: in work mode (sides out) a semi with its trailers, a pickup or any vehicle that fits drives in between them, and the carrier drives over a parked vehicle the same way. Its legs stay solid; in transport mode the gap is too narrow for most vehicles, and while the arm is down the whole carrier is in the way. A container hanging on the arm does not stop a truck driving under it, so it can be set down onto the truck's flatbed.
- **The carrier shows where its container will land only once it stands.** While it drives with a container on the arm, the green or red landing mark is hidden; stop and it appears.
- New self-check: a semi drives under the carrier, its legs and lowered arm stay solid, and the carrier drives over a parked pickup.

## 0.1.46 · 3 Dec 2026
- **The revs climb steadily and slower.** The engine pulls the same all through a gear (no more torque curve), so the revs rise at an even pace, and the pull is half of 0.1.45's. Each gear now lasts about 1.1 to 1.8 s. Times to 90% of top speed: pickup about 6 s, dump truck about 7.5 s (10.5 s full), semi about 9.5 s, container carrier about 4.5 s. The revs never jump up faster than 1.5 times the idle-to-red-line range a second, so pulling away they climb instead of leaping.
- **Shipping containers fold open for crates and items.** On the ground, click a shipping container and both side walls fold down flat. The floor and the two walls then hold 12 item slots for each 2x2 place, three times a flatbed place's 4. A small container takes 12 crates or items, a medium one 24 and a large one 48 (up to 432 items in crates of 9).
  - Crates and items go in and come out by hand like on a flatbed: right-click to put down or take, click a crate to open it. Traffic barriers and the pump lie on 2 slots, as on a flatbed.
  - Click an end wall to fold the walls up again: everything inside stays in it and rides along.
  - The walls only fold down on the ground, with room on both sides (no building, vehicle, trailer or container in the way). A container with its walls down is as wide as its wings, and neither the crane's cables nor the container carrier lift it.
  - The save keeps the walls down and what is in the slots.
- **New building: the scrapper** (Yards card "Scrapper", 3x3, as many as you like). It is laid out like the crusher, and its site needs what a crusher's does; a finished one starts switched off, and it needs power from a plant touching its lot and water in its tank.
  - **8 input slots with a button panel each**, laid out like the foundry's output: the 8 panels stand in a column right against the building's side wall (a square past each end of it), each with a 2x2 input slot in front of it, marked SCRAP IN with how many items wait. Set metal items on a slot (loose, in crates or in crates on pallets) and click its panel's red button: what lies on that slot is scrapped one item a second until none is left, then the button goes off. A click while it scraps stops it. The panel's light is green while it scraps, amber with metal waiting on its slot and dark when it is empty. The buttons are kept in the save. Inside, the desk window's **Scrap all slots** button presses every slot's button that has metal on it at once (it reads Stop all slots while they all run, and stops them). Each burns 0.1 t of the plant's coal and 1 L of water. Glass, cones, hoses, saplings and wooden crates or pallets are not scrap and stay on their slot; nothing off the slots is taken.
  - **What each item gives:** iron and steel ingots, canisters, traffic barriers and fuel tanks 0.1 t iron scrap; hitches and the cables 0.2 t; copper ingots and copper wire 0.1 t copper scrap; signs 0.1 t of each; the water pump and the chainsaw 0.2 t iron and 0.1 t copper.
  - **Two stores and two pipes, like the crusher's sand and gravel:** iron scrap from the pipe on the building's wall, copper scrap from the yard's pipe. Park a bulk bed under a spout and hold Space. Both stores start at 50 t and upgrade together in its window. With a store full it waits.
  - **Its window** (the desk inside) shows the stores, what waits on the input slots, the status, what each item gives, the storage upgrade and the pipe icon / text switches.
  - The building: a shredder hall under a ridged sheet roof, a flat-roofed annex with the feed hopper full of scrap, a dust cyclone and a magnet crane's boom.
- **New bulk cargo: iron scrap and copper scrap**, with their own heap icons, bed and pipe colours and pipe labels. They go into any bed that takes coal, rock or ore, and into bulk containers. The foundry's grate takes them, paid €10 a ton (ore pays €14): copper scrap into its copper ore storage, iron scrap into a new **iron scrap storage** of its own (50 t, upgraded on its Upgrades tab like the others).
- **The water pump moves fuel too**, with the same hoses: a hose goes on a fuel tank's coupling (its one hose point) by clicks, like on a liquid tank's hatch. Fuel goes only into fuel tanks, and nothing but fuel into them: a pump with fuel on its IN hose and a liquid tank on its OUT hose waits ("the OUT tank takes no fuel"), and the other way round ("the OUT tank is a fuel tank: it takes only fuel"). The garage's and the fountain's taps still never take a fuel tank. **Check:** a new one in the pump group (hose on the coupling by clicks; fuel into a fuel tank; not into a liquid tank; water not into a fuel tank; the tap ignores fuel tanks; a hose hung on a fuel tank's rack; and the pump running in the game's own loop).
- **Fixed (a bug of this version): water pumps did not pump, and gates did not tick, in the game.** When the fountain's taps were added to the game's tick, a comment at the end of that line swallowed the calls after it. The checks ran the pump directly, so they did not see it; the new pump check runs the game's own loop.
- **Fixed: refuel zones coming out by themselves.** With a mouse, a parked fuel tank's refuel zone is clicked out and clicked back in. But the game put every parked fuel tank's zone out (as on a touch screen) whenever the mouse left the game: onto a building's window when walking onto a control pad, or out of the browser. So after a visit to a building the zone was already down. Now only a touch screen puts the zones out by themselves. **Check:** the fuel group now also checks that with a mouse the zone stays in when the mouse leaves the game, a click puts it out, it stays out, and a second click picks it up.
- **Fuel and liquid tanks are marked so they can't be mixed up, whatever their paint:** every fuel tank (fuel trailer, fuel tank containers, a fuel bed) has yellow and black hazard stripes across both ends (in place of the small orange plates and the FUEL diamond), and on top the same hose rack as a liquid tanker's: hang a hose on it to carry it, take it back with a click. Every liquid tank (liquid tankers, tank containers, a liquid bed) has a white band across the middle with a blue water drop on each side. Their shapes are swapped too: liquid tanks are now the rounded ones and fuel tanks the boxy ones. On a fuel tank the rack sits on the upper half so it never covers the fuel gauge, the gauge is drawn last between the hazard stripes, and there is a hose coupling (a capped outlet with a red valve handle) at the other end from the rack.
- **Pins and pings on the map.** The Map tab has a **Pin / Ping** switch next to its tabs; a click on the map (not a drag) does what it is set to.
  - **Pin:** a numbered pin of your own where you clicked, up to 9. A click on a pin takes it away, and the others close up their numbers. Only you see your pins; they are kept in your save. They show on the map, the minimap and in the world, and when one is off the screen an arrow at the screen's edge points to it with its number and how far it is.
  - **Ping:** rings where you clicked, in your colour with your name, that every player in the game sees for 5 seconds (on the map, the minimap and in the world, with an edge arrow when off the screen). It travels with your position, like a chat line.
  - **Check:** a new group, pins: the switch; a click sets a pin where clicked, a drag does not; a click on a pin takes it away and renumbers; 9 at most; pins in the save; in Ping mode a click sends a ping and sets no pin; another player's ping shows once with their name and colour; pings go after 5 s.
- **GPS to pin 1.** A light blue line along the roads from you to pin 1, on the minimap and on the big map (drawn and live), shown only when pin 1 can be reached on asphalt roads. It follows how the road pieces actually join (two roads side by side that do not join are not a way), goes through the big curve, big T and big crossroads, and keeps to asphalt only: every road is asphalt now, and road kinds to come will not be used by it. Its ends: the road you are on or the nearest within about a tile and a half, or, inside a yard, the roads outside its gates; the same for pin 1. Take pin 1 away and it routes to the next. It is worked out again as you move (at most every 0.4 s).
  - **Check** (pins group): on a road network built for it, a route through a big crossroads; none across a gap (and one once it is filled); none to a road right beside mine that does not join it; none over a road that is not asphalt; none to a pin far from any road; inside a yard its ends are the roads just outside its gates.
- **Containers bought in the shop come in the player's colour** too (water tank, fuel tank, log, bulk and shipping containers), like the start kit's and like a bought trailer (the fuel trailer and the liquid tankers already did: their colour starts as the player's on the buy screen). Before, a fuel tank container was always red, a log one olive and the others blue. The fuel station's own container stays red. **Check:** a new one in the shop group buys each container and checks its colour, and that the fuel trailer's colour starts as the player's.
- **The start kit's three containers** (bulk, tank and log, behind the garage house) now come in the player's colour, the one picked for the starting pickup, for the first player and for anyone who joins. **Check:** a new one in the start group gives a pickup of one colour the start kit and finds all three containers in it.
- **New building: the fountain** (Yards card "Fountain", as many as you like). It gives **water for free**, so you no longer need the garage tap and its bill.
  - **The yard:** 3 x 2 chunks with **two gates on its long side** (drive in at one, out at the other, like the fuel station). The pump house (a walk-in room with the control pad and the main lever) stands in the middle of the back row, a square clear of the wall, with a round open **water tank** on its left and a water post with a tap in front of the tank. It needs no tank container of its own.
  - **Built like the other yards:** a new fountain is a construction site that needs **50 t of coal, 50 t of rock and 50 t of sand**, tipped on a grate in the middle of its lane (paid as at any site). Its yard has worn wheel tracks from each gate across the grate and out the other. Finished, it starts switched off: click the lever in the pump house.
  - **The pump fills the tank:** while switched on and powered by a plant touching the yard, it puts 5 L a second into each tank, up to 3,000 L, burning 0.1 t of that plant's coal for every 100 L.
  - **The tank fills visibly:** the water spreads over its sloping floor as the level rises, a gauge on its rim shows how full it is (green when full), and a jet plays in the middle while the pump fills it.
  - **The tap works like the garage's:** put a hose (shop, Items) on it and click a hatch of a liquid tank. It fills 15 L a second from its own tank while there is water in it; an empty tank's tap is shut and says why. No bill, and nothing pays for delivered water.
  - **Upgrade: a 2nd tank** (€800, bought in its window): 3,000 L more on the other side of the pump house, with its own tap, so two tankers fill at once. Until then its place is marked.
  - **Upgrade: a faster pump** (3 levels: €400, €800, €1,200, bought in its window): each level adds 5 L a second per tank, up to 20 L a second. The coal per litre stays the same.
  - **Its window** shows the pump's status, each tank's level, what is on each tap, how much water it has given and which plant powers it.
  - Lots whose sides differ by an odd number of chunks now turn about a chunk corner, so the 3 x 2 lot stays on whole chunks however it is turned.
  - A guest's new scrapper is now also applied on every other player's map (the scrapper's map step was missing there).
- **Steel is now made from iron scrap and coal** in the foundry (0.1 t of each a steel ingot, as before), not from iron ore. Iron ingots still come from iron ore. The foundry's window lists the iron scrap storage, and the story's steel goal says where the scrap comes from.
- **Check:** a new group, scrappers: the card builds two, each a site at the crusher's cost finished switched off; powered, each scraps the items on its own input slots (loose, in crates, in crates on pallets; nothing off them), only from the slots whose button was pressed (by a click, one slot alone first; then the button inside presses exactly the slots with metal), one a second into the right tons of its own iron and copper scrap, burns coal, leaves glass, waits with a full store, pours iron scrap into a dump truck, is in the save and is demolished. The foundry's grate check takes both scraps (iron scrap into its own storage). **New group, fountains:** the card builds two (one turned), each a 3 x 2 lot on whole chunks with two 1-chunk gates on its long side, its pump house in the middle of the back row and both tanks, taps and the site grate inside its walls, with no tank container; each is a site needing 50 t of coal, rock and sand (a dump truck on the grate delivers and is paid), gives no water until finished, and is finished switched off. Switched on and powered, the pump fills its tank 5 L a second, burning exactly 0.1 t of coal per 100 L, and stops at 3,000 L; a hose put on the tap by clicks fills a tanker 15 L a second from that tank, costing and paying nothing and not going on the garage's bill; switched off it pumps nothing and its tap gives only what is left, then says the tank is empty; without power it pumps nothing. The 2nd tank cannot be bought without the cash, costs €800, brings its own tap (not there before), is filled by the pump too, and its tap draws from it alone. The pump upgrade is refused without the cash, costs €400 + €800 + €1,200 for its 3 levels and no more after that, and then fills each tank 20 L a second. Tanks, upgrades and water given are in the save; demolished. The Yards list now has one card more, and the power check counts a fountain's power without water in its yard. The foundry's steel check makes steel from exactly 0.1 t of iron scrap and 0.1 t of coal, takes no iron ore, and makes none with no iron scrap (saying it needs iron scrap). The Yards list now has 15 cards.
- **Check:** a new group, containers (4 checks): folding down and up by clicks with 12 slots a place in all 3 sizes; crates in and out by hand on a wing and the floor, opened in place, an item in its own slot; crates staying in when folded, lifting only when folded, no folding on a flatbed or without room; the save. The tractors' off-road speed check and the carrier's speed check give the slower gears more time. Test save v0.1.45 kept.

## 0.1.45 · 2 Dec 2026
- **Gears and revs.** Every vehicle now has an automatic gearbox:
  - **Gears:** ATV, car, pickup and mini-bus 5; dump and crane trucks 6; semi truck 8; tractors 6; forklift 2; container carrier 3.
  - **Shifting:** it shifts up near the red line (sooner when you lift off) and down as the revs fall. Braking, it drops a gear or several at once and shows 1st just before stopping. Standing still it shows N, and backing up R.
  - **It changes how they drive:** each up-shift cuts the drive for a moment (0.25 s on the ATV to 0.6 s on the semi) and the vehicle rolls on. Low gears pull hard and high ones gently, and the engine pulls best in the middle of its revs. Pulling away, the clutch slips so the revs stay up.
  - **Loads slow the pull:** bulk in tons, water and fuel by the litre, a log as half a ton, against the engine's horsepower. A full dump truck takes noticeably longer to get up to speed.
  - **Top speeds are unchanged:** each vehicle reaches its top speed in top gear at the red line, where the limiter holds it. Getting there takes longer than before (a pickup about 2.5 s to 90% of its top speed instead of 1 s, a semi about 5.5 s).
  - **The rev counter** sits beside the speed dial: revs a minute in thousands up to a little past the vehicle's red line, the red zone marked, and the gear in the middle (amber while it shifts). Small touch screens still hide both dials.
  - **The engine sound follows the revs,** so you hear it climb through each gear and drop on every shift.
- **The container carrier turns much tighter.** Its wheels steer up to 75° (was 32°) and keep their full lock at speed. With all-wheel steering its middle now goes round a circle about 2 units across, so it nearly turns on the spot (was about 11). At full lock it slows to half speed and turns about 80° a second in transport mode, 40° in work mode. With front or rear steering only the circle is about 8 units across (was about 23); it can't get smaller than the wheelbase allows.
- **While driving, the chat sits beside the dashboard** at the bottom left, not above it. On foot it stays where it was.
- **Check:** a new group, gears (15 checks): every vehicle kind has a gearbox and goes up through every gear in turn to its top speed without passing its red line; a shift cuts the drive; braking shifts down to 1st, N standing, R backing up; a load slows the pull; the rev counter shows the revs and gear. The carrier's steering check also measures its turning circles. Test save v0.1.44 kept.

## 0.1.44 · 2 Dec 2026
- **New vehicle: the container carrier** (Loaders, €2,800). It is a straddle carrier: two long legs on 4 wheels each, joined by beams high over the ground, with the cab on the left front corner. It has no hitch and only one engine.
  - **Very slow:** 10 km/h in transport mode and 5 km/h in work mode, forwards and backing up, on the road or off it. For long trips it drives up a long semi ramp trailer in transport mode (not in work mode).
  - **C: work or transport mode.** In work mode the sides slide out, leaving room between the legs for any container. In transport mode the sides come in, so it is narrower and faster, and the arm stays up. It only switches when stopped with the arm up. The sides will not come in while a container is on the arm or lies between the legs, and will not go out without room.
  - **V: steering.** All-wheel (front and rear turn opposite ways, the tightest turn), front only, or rear only (the back swings out).
  - **Q / E: the arm stretches / draws in**, one container size a press: small (2 long), medium (4, where a new carrier starts) or large (8). It only locks onto a container of its own length. While it holds one, its length stays.
  - **Space: lift or set down, by itself.** Drive over a container so it lies straight between the legs (either end first) and press Space. The arm goes down, locks on (the twist locks turn green) and comes back up with the container. Press Space again to set it down: the arm lowers, lets go and comes up. The container goes onto a flatbed under it (a semi flatbed trailer fits between the legs) or square on the grid on the ground. Space only starts when it will work; otherwise it says why (wrong length, nothing under the arm, no room). The container under the carrier is outlined yellow when the arm fits it and red when it doesn't. Where a carried container would land shows green, or red if it can't go there. The arm only works in work mode with the carrier stopped, and the carrier does not drive while the arm is down. It takes every container: shipping, bulk (its load stays in), tank and fuel tank, in all 3 sizes.
  - A panel on the dashboard shows the mode, steering, arm and what it holds. On a touch screen, Q and E show as the arm's stretch and draw-in, and C and V as mode and steer.
  - The save keeps its mode, steering, arm and the container on the arm. A carrier that is sold or stored lets go of its container where it stands.
- **Log containers in 3 sizes:** small (3 logs, €180), medium (6, €320) and large (12, €600). Each is a flat rack in a container frame: a timber floor between two end walls, with stakes along the sides. Logs go in slots of 3 like on a log trailer, and long logs fit too. They are loaded and unloaded with a log claw (forklift or crane) or the crane's log grab, on the ground or on a flatbed. They are lifted like any container, with a crane truck's cables or the container carrier, and keep their logs. Sold in the shop's Items tab with the other containers.
- **Start:** a new game's garage now also has a small log container behind the house, beside the small bulk and tank containers and in reach of the garage crane.
- **Check:** a new group, carrier (13 checks): modes, steering, speeds and the ramp trailer, picking up, carrying and setting down all 3 sizes, the flatbed, the arm's limits, the sides, the save, and the 3 log containers (claw on and off, carried full and set on a flatbed).

## 0.1.43 · 2 Dec 2026
- **The factory is reworked, the shop's way.** A 3 x 3 lot (was 4 x 3) with the building in the middle.
  - **Output, on your left as you drive in:** 8 panels against the building across the whole chunk, each output slot in front of its panel. On a panel you pick what goes onto its slot: pallets stack on an empty slot (up to 5), crates go onto the pallet on it, items go into crates on that pallet (empty ones, or ones already holding the same item). The light is green when the slot has room.
  - **Input, on your right:** 8 input slots against the building, no panels. Lay the materials there: loose, in crates, or in crates on pallets; pallets of planks count too.
  - **Orders inside:** the control panel lists every product with +1, +10 and Clear, shows whether its parts are there and how many of its output slots have room, and says what it is making or why it waits. One item a second. Parts are taken and paid when each item is made (planks €100 a pallet, ingots at their value).
  - **Products:** pallet, crate, hitch, canister, **copper wire** (new item, from a copper ingot), traffic barrier, bar sign, number sign, water pump, chainsaw, bag of saplings.
  - The CARGO IN and ITEMS pads, the job queue and the storages are gone. Older saves are paid for what the storages held and for what lay on the old ITEMS pad.
- **The foundry is reworked too.** A 3 x 3 lot (was 4 x 3).
  - **Input:** a 16 x 4 grate on your right as you drive in, beside the building. It takes iron ore, **copper ore** (€14 a ton), coal and sand into four storages of 50 t, each with upgrades.
  - **Output and orders:** like the factory: 8 panels with their slots on the other side, items ordered inside and made one a second, only into crates on pallets.
  - **Products:** iron ingot (0.1 t iron ore), steel ingot (0.1 t iron ore + 0.1 t coal), **copper ingot** (new item, 0.1 t copper ore), glass (0.1 t sand).
  - The CARGO IN and ITEMS pads, the queue and the pallet, crate and bar storages are gone; older saves are paid for what they held.
- **Factory and foundry:** every item burns 0.1 t of the power plant's coal and 1 L of the yard's water. No kg anywhere. Iron and steel are now called iron and steel ingots.
- **Several foundries and factories:** both can now be built as many times as you like from the Yards list, each with its own site, slots, panels, orders, switch, tank and power. Every kind of building can now have copies.
- **Fuel tank containers** in 3 sizes (150, 400, 800 L; €250, €450, €850). Filled at a fuel station's pumps; parked or on the ground they put out a refuel zone like a fuel trailer.
- **The fuel station sells only the fuel in the fuel tank container in its FUEL TANK bay.** A placed station gets a full medium one (400 L); stations in older saves get one when the save loads. Empty, it sells nothing; its window shows the litres left. Nothing makes fuel yet.
- **Night:** only the lamps over the building entrances and on powered yards' pillars light up. The shop and the fuel station no longer glow all over, and the yards are no longer floodlit.
- **Sawmill:** the LOGS IN spot is 2 x 2 (was 3 x 2) and every saw line moved half a square, so the saw, the belts and both spots sit on the tiles.
- **Lumberyard:** its tank container stands by the building's door, off the plots; one still by the gate moves there.
- **Check:** new groups factory, factories, foundry, foundries and night, and new checks in fuel, saws and lumberyard. Test save v0.1.43 kept.

## 0.1.42 · 1 Dec 2026
- **Fix: lumberyards placed before 0.1.40 had no tank container**, so their trees could never be planted. Each one now gets its small tank container by the gate (right of the gate away from the building, as you drive in), once. If you later take it away, it is not given again (saved as `wt`).
- **Check:** for the one-time tank, its place, the save, and not getting it back once taken away. Test save v0.1.42 kept.

## 0.1.41 · 1 Dec 2026
- **Fix: the ground flickered.** Since 0.1.40 the lumberyard's planting threw away all the ground's cached pictures every half second, even when nothing was planted or grew. The whole ground was redrawn twice a second, and chunks flashed plain green while they were made again. Now the pictures are only made again when a tree is planted or grows a stage.
- **Check:** a few seconds of play must leave the ground's pictures alone. Test save v0.1.41 kept.

## 0.1.40 · 1 Dec 2026
- **The lumberyard runs on water and power, and starts with no trees.**
  - A newly finished lumberyard has 21 empty planting spots (small dug holes) on its back wall. The wall upgrades lay out empty spots too ("Lay out the east wall", same price). Lumberyards already built in older saves keep their trees.
  - **Planting a tree** takes a sapling from a bag of saplings on the building's floor, **1 L of water** from the lumberyard's new tank container and **1 coal** burnt at the power plant that feeds the yard. The yard is fed like the other buildings: a wall touching the plant's yard, with the plant's levers on. If any of the three is missing, the spot waits.
  - Once planted, a tree grows by itself: young the next day, grown the day after.
  - The tank container stands just right of the right-hand gate as you drive in, away from the building.
  - The lumberyard window shows grown, growing, stump and empty-spot counts, the water in its tank and which power plant feeds it.
  - Empty spots, planting and growth are saved and shared.
- **Chainsaw: hold the click.** Felling a tree or cutting a log only goes on while the mouse button (or finger) stays down. If you let go, the cut stops and nothing falls. You can't walk while the chainsaw is cutting.
- **No getting out of a moving vehicle.** While it moves, neither the driver nor a passenger can get out or change seats, and no seats show when you hover over it. Stopped, your own vehicle's seats show as before. While you sit in a vehicle, other vehicles' seats never show.
- **The clock:** 1 real second is 1 game minute, by night too. The night now takes 9 minutes (it took 5), so a game day lasts 24 minutes.
- **The water pump lies on 2 item slots of a flatbed**, like a traffic barrier, and comes off whole. A pump from an older save lying on one slot comes off without taking the item next to it.
- **Construction:** the sawmill needs 24 logs (was 10) and now also 25 t of sand. The crusher needs 12 logs (was 20).
- **Lumberyard site tracks:** a lumberyard under construction now has its worn tracks, from each gate round behind the building onto the grate.
- **Fixes:**
  - A coal mine, and the car wash, now use the last drops of water, so an empty tank is really empty.
  - Tank gauges show empty below half a litre. They used to show a sliver for a few drops.
- **Check:** new checks for each of these. When a check now fails with an error, the report shows where it happened. Test save v0.1.40 kept.

## 0.1.39 · 1 Dec 2026
- **The game draws much less.** Vehicle and trailer shadows used to be rebuilt from scratch every frame for everything on screen. That took most of each frame and could make other tabs stutter (a YouTube video, for example). Now each shadow is made once into a small picture and reused. It is made again only when that thing turns or changes, or when you zoom or turn the view. In the test scene the shadows went from about 20 ms a frame to about 0.2 ms, and the whole picture near the coal mine from about 20 ms to about 3 ms. Shadows look the same, except that where two vehicles' shadows overlap, the overlap is now a little darker.
- **The yards' tank containers stand by the entrance:** against the gate wall, on your right as you drive in, about a tile clear of the gate's pillar. This applies to every yard with one; the fuel station keeps its tank in its water bay. **The yard's storage sign moved to the left of the gate** to make room. In older saves, a tank still in its old corner, and a sign still in its old spot, move to the new places.
- **Dirt builds up three times more slowly again:** fully dirty after 540 squares off the road (was 180) and 8,100 on it (was 2,700). It looks as strong as before, but the mud spots keep to the sides by the wheels instead of covering roofs and windscreens.
- **Finances:**
  - **Shop:** the crane truck costs €3,500 (was €1,800) and the forklift €400 (was €250). Containers are priced like the trailers of the same size: bulk €200 / 350 / 650, tank €250 / 450 / 850, shipping €150 / 300 / 550 (they were €3,000 to €10,500).
  - **Unchanged:** the dump truck, the semi, the other vehicles, trailers, items, attachments and fuel tanks.
  - **Rewards:** coal €10/t and logs €20 stay. Rock now pays €12/t (was €10), iron ore €14/t (was €10), sand and gravel €16/t (was €15), and a pallet of planks €100 (was €60, less than the 4 logs it takes). The crusher still buys rock at €15/t. The foundry window and the power plant hint read these prices.
  - **Water bill:** €0.10 a litre (was €0.05); the tap shuts at an unpaid bill of €150 (was €100). Fuel stays €2.50 a litre, and water and fuel use are unchanged.
  - **Garage:** a full repair costs 25% of the vehicle's price (was 30%). Towing one home costs €50 plus 5% of its price, about €70 for a pickup and €225 for a crane truck (it was €100 flat).
- **Check:** new checks for the shadow pictures being reused, the tank and sign places at every yard, and moving old ones. Test save v0.1.39 kept.

## 0.1.38 · 1 Dec 2026
- **New start.** A new player starts with a **flatbed pickup** (with a hitch) stored in the garage and **no trailer**. Behind the house stand a **small bulk container** and a **small tank container**, one on each side of the garage crane's foot, right under the circle its hook swings on. The 2 short hoses and the water pump are still on the house floor. Joining players get the same. The first goals' hints now explain lifting the tank container onto the flatbed with the garage crane and filling it at the tap (150 L).
- **The garage crane.** A small slewing crane stands on a 2 x 2 concrete foot behind the house, in the back wall's left-hand corner (the tap is in the right-hand one). The foot is solid.
  - **Boom:** a fixed 4 squares. It does not slide out.
  - **Cables:** they stay on the hook for good. It lifts what the crane truck's cables lift: vehicles, trailers, containers and attachments.
  - **Controls:** a **CRANE pad** inside the house, in that corner, 1 tile from the walls. Step on it and you work the crane: A / D swing, Q / E turn the load, Space lifts or sets down, V picks what hangs on the hook. The camera follows the hook. A click or Esc steps you off.
  - It runs off the garage's power, so it uses no fuel. Every garage has its own.
  - **Not yet:** its turn is not saved, something hanging on it when you save is left where it hung, and in multiplayer other players may not see it swing.
- **Bulk containers in 3 sizes:** small (5 t, 1 place), normal (10 t, 2 places) and large (20 t, 4 places), at €3,000, €5,000 and €9,000. Each is an open-top bin in a container frame, and you can see the load in it. It takes coal, rock, ore, sand or gravel while it hangs on a crane's hook, and now **also while it sits on a flatbed**: load it under a pipe or unload it on a pad with Space, like a truck bed (V selects it).
- **Shipping containers take no bulk any more.** They are for pallets, crates and items, which comes later; for now they hold nothing. In an older save, a shipping container with bulk cargo in it becomes the bulk container of its size, keeping its load.
- **Bag of saplings** (Items, €125, one hand). It holds 25 saplings.
  - A felled lumberyard tree now stays a stump until it is planted. Set a bag down on the floor of that lumberyard's building: every stump there is planted from it, one sapling each, and grows back over 2 days. An empty bag is thrown away.
  - A bag in another lumberyard, on the ground outside or in a crate does nothing. Plantings are saved and shared.
  - In older saves, lumberyard stumps still waiting need saplings too. Trees outside lumberyards grow back on their own, as before.
- **Lumberyard trees fit the squares.** Each trunk stands in the middle of a square, one every 2 squares along the wall, 1.5 squares in from it. There are 7 trees per plot (was 4): 21 on the back wall, 63 when fully upgraded. The crowns are smaller and just touch. A felled tree's log lies on whole squares.
- **Every log is one thickness:** the width it has when 3 short logs lie side by side on a log trailer. This goes for short and long logs, loose, held or loaded. Before, a loose log was about half again as thick. A tree's trunk and its stump are that thick too.
- **The lumberyard is a construction site again.** A new one, or one placed again, needs 50 t of coal and 50 t of rock, tipped on a standard 16 x 4 grate behind the building. Until it is finished it has no trees or plots and its room is shut. Lumberyards already built in older saves stay built.
- **Control pads moved.** In every building but the shop, the control pad is now on your right as you come in, with 1 empty tile between it and the front wall and 1 between it and the right-hand wall. This includes the garage house and the fuel station. Anything lying where a pad now is gets moved to the nearest free tile.
- **The crane truck's boom and top get dirty** with the truck. Before, only the truck under them did.
- **The log grab (the 3-clamp claw) hangs across the boom** when the crane truck attaches it. Turn it with Q / E as before.
- **The sawmill has no storage sign any more**; older saves lose it. A bar sign you bought and set up there stays.
- **Fix:** the Load bar on the dashboard now fills with sand, gravel and copper ore too.
- **Check:** new checks for each of these. The new-game check also confirms the flatbed pickup and the two containers. Test save v0.1.38 kept.

## 0.1.37 · 1 Dec 2026
- **Hoses come off with one right-click.** Taking a hose off the tap used to need up to four right-clicks: the tap, the end, the tap again to coil it, then the tap once more. Now **one right-click puts the whole hose in your hands**, from wherever you point:
  - **Tap hose:** right-click the tap (also while the hose is filling a tank, or while you hold its end), the end on the tank's hatch, the end lying on the ground, or **the hose itself**.
  - **Pump hoses:** right-click the pump, its port, the end on a tank or on the ground, or the hose itself. This now also works while you hold that hose's end; before, the end had to be put down first.
- **The hose itself can be clicked:** pointing at it lights it up yellow (red if it is too far away). The hint line says what a right-click does.
- **Left clicks are unchanged:** put the hose on, connect it to a hatch, take the end into your hand.
- **The sawmill site's unloading grate is further back.** While a sawmill is under construction, its grate now sits in the yard's last chunk, the one furthest from the gate. Before, it was one chunk nearer, in the middle of the yard. This is the same for copies and whichever way the yard is turned. The wheel tracks on the site's dirt lead to the grate's new place. The finished sawmill's pads are unchanged. A new check in the sites group covers it, for all 4 turns.
- **Vehicles get dirty three times more slowly.** Off the road a vehicle is fully dirty after 180 squares (before: 60). On the road it takes 2700 squares (before: 900). Bulk cargo still adds 30% (`DIRTOFF`, `DIRTRD`).
- **A trailer hitched behind another trailer can no longer fold in under it.** For example, a small trailer behind a semi trailer used to be able to swing round and slide under it. Neighbouring trailers in a rig are now solid to each other; it now stops at about 125°. A dolly and the semi trailer on it are the one exception, since that trailer sits on the dolly by design. Other pairs were already solid: a semi trailer with a dolly between it and the next semi trailer, and your trailers against parked ones. A new `rigs` check covers it.
- **Walking inside buildings is animated again.** Inside a building the player is drawn twice a frame: in the room, and where the building stands. The two places reset each other's stride, so the arms and legs stood still. Each place now keeps its own stride (`walkSw`). This also covers other players. A new check in the walking group covers it.
- **Containers snap to the squares.** Every container (small, normal and large, dry and tank) **lying on the ground** lies square on the grid: turned to the nearest quarter turn, with its edges on the square lines. That holds however it got there: set down with the crane, bought on the NEW PURCHASES pad, a yard's tank container, an old save, or left behind when its flatbed went away (`snapConts`, every frame). While a container hangs on the crane's cables, the outline shows where it will land. **On a flatbed** it keeps to the flatbed's places, as before. Two new checks in the crane group cover this.
- **Dirt follows the vehicle's shape.** Mud used to fill each vehicle's whole rectangle, including the empty corners round a tractor's narrow bonnet and big tyres. Now it is cut to the vehicle as drawn: the bonnet, cab, tyres, a trailer's frame. This works on every vehicle and trailer, at any zoom. The film and spatter are as before. A new `dirt` check draws every vehicle and trailer kind clean and fully dirty, and checks that no dirt lands where the clean one has nothing.
- **Shadows follow the vehicle's shape too.** Every vehicle and trailer now throws the shadow of what is drawn: a tractor's shadow has its bonnet, cab and big tyres, not a box. Each part still throws a shadow as long as it is high, so a semi's cab throws a longer shadow than its chassis. Overlapping shadows still don't darken each other. The crane (its boom high in the air) and the forklift (forks, claw) keep their old box shadows. A new check in the dirt group: no vehicle throws more shadow than its boxes, and a tractor clearly less.
- **Check:** the water group checks a one-right-click take-off from each of the five places, and the pump group checks it from the port, the pump and the hose while holding the end. Both checks fail on the old code.

## 0.1.36 · 29 Nov 2026
- **New building: the copper mine.** It works like the iron mine, with copper ore in place of iron ore. Build one from the Yards list (Copper mine, 3 x 3; R turns it). You can build as many as you like.
  - **Site:** it starts as a site and costs the same as an iron mine: coal 50 t, rock 50 t, gravel 50 t and 20 planks, delivered to its unloading pad.
  - **Switch:** a finished copper mine starts switched off. Go inside and use the main switch on the back wall.
  - **Power and water:** it needs power from a power plant touching its yard, and water in the tank container by its gate. It burns 1 t of the plant's coal for each ton of copper ore it makes.
  - **Loading:** park under the ore pipe behind the building and hold Space to load copper ore. It goes in the same bulk beds as coal, rock and iron ore.
  - **Desk window:** shows the mine's status, its storage upgrade (+50 t a level) and the icon and text on the pipe.
- **Each copper mine has its own** place, yard, site, switch, store, upgrades, pipe, tank and power. `/tp coppermine` takes you to the first one, then `/tp coppermine2` and so on.
- **The building:** a pit head under a copper roof gone green with verdigris, with a steel headframe and two sheave wheels over the shaft on the lower wing. Its yard has copper-coloured trim.
- **New cargo: copper ore.** It is green, with copper glints, on beds, on the pipe, in the cargo list and on yard signs. **Copper ore has no use yet:** nothing buys it, and the foundry does not take it.
- **Fixes along the way:**
  - The desk window of an iron mine or quarry copy now shows that copy's own status and colour, not the first one's.
  - An iron mine copy's pipe now has the iron mine's colour.
- **Check:** a new `coppers` group. It builds two copper mines from the card, finishes them, powers them, checks that each mines ore and fills a dump truck under its pipe, then checks the save and demolishes them. The copper mine is also in the buildings group and in the test worlds, where it stands in the old lumberyard's place.

## 0.1.35 · 28 Nov 2026
- **The lumberyard is rebuilt: a 5 x 3 yard, as many as you like.** Build one from the Yards list (Lumberyard, 5 x 3; R turns it).
  - **Layout:** the building stands in the middle of the front row, with its door facing into the yard. There are **two gates** in the front wall, one either side of the building: drive in one, round behind the building, and out the other. Plots run along the back wall and both side walls, and the two back corners are plots too.
  - Nothing spawns there: trees grow, and you fell them.
- **Trees:**
  - A new lumberyard comes with its back wall planted (3 plots, 4 trees each, already grown). The trees stand 2.5 squares in from their wall.
  - Felled with the chainsaw, a tree falls **in toward the yard** (not away from you) as one 1x8 log. The log stays inside its plot, clear of the walls and the building.
  - A stump stays behind, and the tree grows back over 3 days.
- **Upgrades:** the control pad in its room opens its window.
  - The east wall with its back corner costs €600, then the west wall with its back corner €1,000: 9 plots and 36 trees in all.
  - Newly planted trees are grown.
  - The window shows how many trees are grown, growing and stumps.
  - Plots still to buy show as grass with a dashed edge.
- A lumberyard needs no power and no water: it has no main switch and gets no tank container.
- **The old 4 x 3 lumberyard is gone**, with its log station, log production and site. An older save loses it from the map; whatever lay in its yard stays on the ground. The goal "Build the lumberyard" is now "Place a lumberyard".
- Demolishing a lumberyard takes its trees with it. One built again starts with its back wall grown.
- **Logs lying free are solid, every size** (1x2, 1x4, 1x6, 1x8): they stop vehicles, the trailers they pull, and the player on foot.
  - A log held on forks or a grab, laid on a flatbed, or in tow is not solid.
  - Logs never stop each other, so a tree can fall over a log and logs can lie across one another.
  - A rig that a log already lies against or under (one just set down, or a tree felled onto it) can still drive off it.
- **On the crane, the log claw lifts long logs too** (1x4, 1x6, 1x8), just like the log grab. On the forklift the claw still takes only 1x2 logs.
- **Long logs on log beds.** A crane (claw or grab) lays a long log along a log bed. It needs length / 2 slots in a row, each slot being a place for 3 short logs:
  - a **1x4** fits the dump truck's log bed, the medium log trailer and the short semi log trailer (2 slots);
  - a **1x6 or 1x8** fits the semi log trailer (4 slots);
  - it is refused on a bed that is too short (the pickup's log bed and the small log trailer have 1 slot).
  - Up to 3 long logs lie side by side, in the same 3 lanes and at the same thickness as short logs in a slot, so they never overlap.
- **Long logs are as thick as a 1x2** (on the ground, held and loaded), with an even width end to end. Only their length differs.
  - A slot holds either short logs or long ones, never both.
  - Long logs ride with the vehicle, can be lifted off again, and are kept in the save.
- **A 1x2 cut with the chainsaw snaps to the grid**: square on, over 2 squares, like one set down by a forklift. This applies whether it comes off a 1x8, 1x6 or 1x4. The longer piece stays where it lay.
- **The saw lines stand right behind the sawmill's building** (they stood in the yard's back row): line 1 starts a square and a half from the back wall of the building, with lines 2 and 3 beside it, 4 tiles apart. A vehicle now drives round the building and the lines as one block, with a wide lane behind them. The lines also run the other way now: LOGS IN at the south end, PLANKS OUT at the north end. A pallet already waiting on an old PLANKS OUT spot stays where it is.
- **Several sawmills.** The Sawmill card in the Yards list now builds another sawmill (4 x 3), as many as you like.
  - Each one is its own construction site (coal, rock, logs) and is finished switched off.
  - Each one has its own lot and gate, main switch, saw lines (line 2 and 3 and longer belts bought in its own window), LOGS IN and PLANKS OUT spots, water tank and power.
  - A log set on its LOGS IN spot rides its own belt into its own saw and comes out as a pallet of planks on its own PLANKS OUT.
  - Sawmills are named "Sawmill 2"… and kept in the save with their place, site, lines, belts and what is on them. A demolished one loses its belts' contents, like the first.
  - Vehicles bought inside one appear at that sawmill.
  - New check (saws group).
- **Several iron mines.** The Iron mine card in the Yards list now builds another one, as many as you like.
  - Each one is its own construction site (coal, rock, gravel, planks) and is finished switched off.
  - Each one has its own lot, gate, main switch, ore store and upgrades, ore pipe and water tank.
  - It takes power and coal from a power plant touching its lot.
  - Iron mines are named "Iron mine 2"… and kept in the save with their place, site, store, levels and switch. Vehicles bought inside one appear at that mine.
  - New check (irons group).
- The "no rock" message under a quarry's pipe now names the right quarry's switch and power (it always spoke of the first one).
- **Several crushers.** The Crusher card in the Yards list now builds another crusher, as many as you like.
  - Each one is its own construction site, needing rock, coal and logs. It is finished switched off.
  - Each one has its own lot, gate, rock grate, main switch, rock / sand / gravel stores and upgrades, sand and gravel pipes, and water tank.
  - It takes power and coal from a power plant touching its lot.
  - Rock unloaded on its grate is paid as before, and crushed only by that crusher.
  - Crushers are named "Crusher 2", "Crusher 3"… and kept in the save with their place, site, stores, levels and switches. Vehicles bought inside one appear at that crusher.
  - New check (crushers group).
- **Several fuel stations.** The Fuel station card in the Yards list now builds another station, as many as you like.
  - Each one has its own lot, two gates, pump with its two FUEL squares, car wash, water bay and small tank container.
  - Each one is closed without water in its own tank, and its car wash uses its own water.
  - Fuel costs the same everywhere.
  - Stations are named "Fuel station 2", "Fuel station 3"…, put down finished, and kept in the save with their place and water.
  - New check (stations group).
- **Several quarries.** The Quarry card in the Yards list now builds another quarry, as many as you like.
  - Each one is its own construction site: 50 t of coal on its own unloading pad. It is finished switched off.
  - Each one has its own lot, gate, water tank, main switch, rock store, upgrades and rock pipe.
  - It takes power and coal from a power plant touching its lot, like the first one.
  - Quarries are named "Quarry 2", "Quarry 3"…, are on the power plant's list of the yards it serves, and are kept in the save with their place, site, store and levels.
  - Vehicles bought in a quarry appear at that quarry.
  - New check (quarries group).
- **Several shops.** The Shop card in the Yards list now builds another shop, as many as you like, like the coal mine, garage, power plant and lumberyard.
  - Each shop has its own lot, gate, small water tank (it is closed without water) and NEW PURCHASES and SELL pads.
  - Each shop has its own shelf of 20 slots inside.
  - What you buy at a shop's counters lands at that shop: vehicles, trailers and pallets on its NEW PURCHASES pad, items on its shelf.
  - Its Sell counter buys what stands on its own SELL pad.
  - Shops are named "Shop 2", "Shop 3"… and kept in the save with their place and shelf. A demolished one is gone; the card builds it again.
  - New checks (shop group, 2).
- **The large tractor is gone: two tractors now, small and big.** A large tractor in an older save becomes a big tractor, with no refund of the difference.
- **The small tractor has its own look** (the big one is unchanged): a compact utility tractor with its own small rounded cab, glazed all round under a roof in the tractor's colour. It has small wheels (the rear ones under round fenders) and a short rounded bonnet with a front weight.
  - The bonnet is shorter as a whole, so the front wheels sit closer in: the wheelbase is 1.44 squares instead of 1.84, so it turns tighter.
  - The body ends 1.8 squares ahead of its middle instead of 2.44.
  - Its seat and hitches are as before.
  - It shows the grey steel hitch places like the big tractor (0.1.33).
- Rotation now works for yards that are not square (a 5 x 3 yard turns about its middle and stays on whole chunks).
- New checks (skid group): solid logs; long logs on log beds with both crane claws. The cutting check now also checks that a 1x2 piece lands on the grid.
- New checks (lumberyard group, 10):
  - the Yards card;
  - the old lumberyard taken off the map;
  - the 5 x 3 lot, its two gates either side of the building, and the door facing into the yard;
  - the trees along the back wall, whichever way the yard is turned;
  - a felled tree lying inside the yard;
  - the window and its upgrades (every tree in place);
  - a second lumberyard;
  - demolishing;
  - no water and no levers.

## 0.1.34 · 27 Nov 2026
- Fix: a skidding hitch bought at the shop now lies on the NEW PURCHASES pad turned 90° (east-west), so a tractor can back onto it and hitch it with C; it lay north-south before and could not be hitched there. The other attachments still point north for the forklift. One already bought keeps its old angle.

## 0.1.33 · 27 Nov 2026
- The tractors (small, big, large) show their hitch places: grey steel out of the back, always there. Two rails and a dark base plate from under the cab to a cross plate; a drawbar from it out to a round pin plate where the trailer hitch goes; a bolted bracket on each side where the skidding hitch's posts mount. Looks only: hitching works as before.

## 0.1.32 · 27 Nov 2026
- New test command **/fill all**: fills every liquid tank with water, to the top: tank containers (on the ground, on a flatbed or in a yard), liquid tanker trailers and the liquid tank beds of trucks and pickups, parked in the garage too. Fuel tanks are left alone, and so is a tank holding another liquid (milk…); the chat says how many were filled and skipped.

## 0.1.31 · 26 Nov 2026
- New vehicles: **three tractors** on the Vehicles+Trailers counter (Haulers), one seat each, one shape in three sizes: the **small tractor** (€600, red, tows small trailers), the **big tractor** (€900, green) and the **large tractor** (€1,500, blue, on twin rear wheels), both towing small and medium trailers (log trailers too). Slow; off the road they keep their full speed and burn no more fuel. A tractor takes **one hitch at a time**: the hitch item (bought in the shop, put on the back by hand) for trailers, or the skidding hitch for long logs. It comes with neither.
- New item: the **chainsaw** (€150, Items counter). Held in both hands; click a grown tree in reach and stay by it: after 3 seconds it falls, away from you, as **one long log** (8 squares long, 1 wide) lying on the ground; cutting it into 1 x 2 logs with the chainsaw comes next. A progress bar fills over the tree and the crown shakes while it is cut. It runs on fuel: a 1 L tank (a new one from the shop comes empty), 0.1 L a tree, burnt only while it cuts; empty, it stops cutting and says how to refuel. A small gauge on the saw shows its fuel, and its name and hint show the litres. Refuel it lying on the ground or a floor: hold a canister and click it (it takes what fits); or set it on a FUEL square at the fuel station, where it fills and is paid by the litre like a canister. A felled tree leaves a stump; a young tree grows back and is grown again after 3 days; felling is in the save and shared.
- **Trees:** none grow on the map for now (everywhere outside the yards is grass); they will grow in the lumberyard, still to be designed. Grown trunks are solid; crowns are drawn over everything and fade when you are under one.
- New attachment: the **skidding hitch** (€150, on the attachments counter, comes on a pallet), tractors only (small, big, large). Back a tractor straight onto it (within 30°) and press C: it mounts on the tractor's back (a yellow H-frame, a chain from its crossbar to a hook); C takes it off and leaves it lying. With it on, no trailer can be hitched and no hitch item put on; with a hitch item on, it cannot be mounted. It sits right against the back of the tractor. Back its hook up to either end of a long log and press Space: the log is taken in tow and drags behind, its far end following the hook like a trailer, its length kept; Space lets it go. The tractor is stopped when the dragged log would run into a wall, building, tree or the like. Long logs and the hitch on a tractor are in the save and shared.
- **Long logs come in 1x4, 1x6 and 1x8.** Holding the chainsaw, point at a long log lying free (not in tow, not held, not on a flatbed): a cut line shows at its nearest mark, 2, 4 or 6 squares from an end; click and stay by it: after 1.5 s (0.05 L of fuel) it falls in two, 1x8 → 1x2 + 1x6 or 1x4 + 1x4, and so on. A 1x2 piece is an ordinary log (the log forklift, the log grab, log beds, the sawmill's LOGS IN).
- **The crane's log grab lifts a 1x4, 1x6 or 1x8** (one at a time; from the ground or a flatbed) and lays it along a flatbed with enough free places in a row under the hook: 2 for a 1x4, 3 for a 1x6, 4 for a 1x8 (so a 1x6 and 1x8 fit only the semi flatbed trailer); a shorter flatbed refuses it. On a flatbed it rides along and takes its places like a container. The forklift lifts only 1x2 logs. The skidding hitch drags any long log.
- New check: every vehicle kind has a driver's seat and a cab to walk up to.

## 0.1.30 · 26 Nov 2026
- Pallets lying on the ground are solid, whatever they hold (empty, a stack of pallets, crates or planks): vehicles (and the trailers they pull) and the player on foot are stopped by them. A forklift meeting one square on to any of its 4 sides (90° ± 20°) gets its forks under it, as far as its mast; at any other angle its forks hit it and it stops. The sawmill puts no new pallet on PLANKS OUT while a vehicle or trailer stands on it.
- The sawmill works with saw lines instead of its LOGS pad, plank area and log storage. A line stands beside the building, north to south: a log set on its LOGS IN spot (log forklift or a crane's log grab, €20 a log as before) rides the input belt into the saw; 4 logs make 1 plank bundle, which rides the output belt to PLANKS OUT and waits there as a pallet of planks for the pallet forks. What waits on the belts is its store: a full LOGS IN spot takes no more logs, and with PLANKS OUT taken and the output belt full the saw stops. The saws and belts are solid. All 3 lines stand in the yard's back chunk column, 4 tiles apart. A saw's light: green while it cuts, amber when on and waiting, red when the sawmill is switched off, dark when it has no power. A bundle never goes onto a pallet already waiting on PLANKS OUT: it waits on the belt until that pallet is taken. It starts with 1 line; in its upgrades window line 2 (€2,500) and line 3 (€5,000) are built, and each line's belts are made longer in 3 steps (6 → 10 → 14 → 18 tiles; €600, €1,200, €2,000), which moves LOGS IN north and PLANKS OUT south. Lines, belts and what is on them are kept in the save.
- The sawmill now takes 4 logs for 1 plank (was 1), and burns 4 of the power plant's coal for it (1 for each log, as before). It still saws 1 log a second, so a plank takes 4 seconds. Water: 1 L for each plank made.

## 0.1.29 · 25 Nov 2026
- Demolishing a building no longer deletes what lay on its room floor: those items stay on the ground where they lay, in the now empty lot (the start kit's pump and hoses in the garage house, for example). Its bulk store is still emptied, and its yard sign still goes. Vehicles stored in the garage stay stored and come out of the new garage.
- The crusher's rock unloading place is now a grate like the power plant's (same place and size), with the rock it holds seen in its hopper.
- Unloading goes before a pipe: a rig unloading somewhere (a grate, a pad) while part of it is under a pipe unloads first, and the pipe does not pour during that press of Space. Once it is empty: let go of Space and press it again to load from the pipe (the game says so).
- Fix: a hose on a water pump can be taken off again. Right-click the pump (one hose at a time), either end of the pump, the hose's end on a tank or its end lying on the ground: the whole hose goes into your hands. The pump's ends are also easier to point at.
- The crusher loads by two pipes behind the building instead of its loading pad and the S/G lever (both are gone): a GRAVEL pipe from the building's back wall and a SAND pipe from a housing standing free in the yard (2 squares in from the back wall, on a concrete footing), each spout 5 squares from its housing. A rig under both spouts at once loads nothing and the player is told to move under just one. Icon and text switches for both pipes are in the crusher's upgrade window. The crusher and quarry shop texts now say their vehicles appear beside the building.
- The iron mine loads by a pipe too: an ore pipe instead of its IRON ORE LOADING pad, the same as the quarry's (its colour, 'IRON ORE' lettering, the ore icon, rust-red bits falling while it pours, the two switches in its window). The check covers both.
- The quarry loads like the coal mine: a rock pipe instead of its ROCK LOADING pad. A solid housing on the middle of the building's back wall, the pipe to the middle of the chunk behind it, its spout there (rim green while rock pours, amber with rock to give, grey when empty; grey stones fall while it pours), see-through while a vehicle is under it, 'ROCK' lettering and the rock icon in the spout. Park any cargo space of your rig under the spout and hold Space: 30% of its capacity a second, from the quarry's store. The quarry's window has the two switches (icon, text on the pipe). Before it is built, its site still takes coal on the same spot. Check added.

## 0.1.28 · 25 Nov 2026
- Fix: getting out of a vehicle (or switching its lights) could stop the game step, so the player could no longer move: a vehicle's health was kept in the same field as the crane's hook lamp, and the lamp's on/off overwrote it. Health has a field of its own now, and it is really in the save (it was not), and so is dirt (it was not either).
- A frame error is now shown in a red banner at the top (the version, the error and where it happened, to copy into a report; a click closes it), and the game keeps drawing even when the error is in the game step (the player could not move but nothing said why).

## 0.1.27 · 25 Nov 2026
- Freezes: a mistake in one frame no longer stops the game: the game goes on and says once 'Something went wrong (…)', to be reported. The loops that keep an angle within one turn and the ones along a trailer chain can no longer run forever (an infinite angle or a chain looping on itself used to hang the tab). Looked for after a freeze reported on getting out of the pickup on a rebuilt garage's yard (not reproduced).
- The big map's Build tab, zoomed in, shows the live map under the tools (like the Map tab does), so you see the real ground, roads and yards where you build. A yard picked to be put down shows as a ghost under the mouse: its lot (green where it fits, red where it does not) with its gates, and its buildings' outlines where they would stand, turned with it (R). Zoomed out, the drawn map as before. Check added.

## 0.1.26 · 25 Nov 2026
- Getting into a vehicle sounds new (option G): two clear rising notes, then a short engine blip when the engine can start (no blip with an empty tank or a broken-down vehicle, nor when getting in as a passenger). The old door thud and the five starter cranks are gone; getting out still plays the door and the engine stopping.
- Vehicle health: a new bar under the fuel bar (green, orange under 50%, red under 25%). Every km driven takes 1%; a crash takes 0.25% for each km/h above 5 (a 40 km/h crash: about 9%). At 0% the vehicle breaks down and will not move. In the garage, at the control pad in the house: a stored vehicle shows its health, and its Parts view has Repair (back to 100%, up to 30% of the vehicle's price for a wreck); one broken down on the map can be towed home into a free slot for €100. In the save. Check added.
- The fuel station reworked. Its building is 14 x 10 in the middle chunk (10 across, 14 deep, its door to the front, FUEL on the roof), walk-in, with a control pad in the middle that shows its water, the fuel price and the car wash. A 2 x 8 bay on each long side: the water bay (its small tank container stands in it; any tank container on the yard still counts) and the fuel tank bay (empty, for the fuel tanker to come; the fuel does not run out for now). One pump in the front chunk between the two gates, turned, with a 2 x 2 FUEL square on each side. The shop is gone from the station (no canisters, fuel pickups or fuel trailers sold there), and so are its price board and its VEHICLES area.
- Car wash: across the top half of the station's back chunk (16 x 8), walls along both sides, three brush gantries. Driven through slowly, a vehicle and its trailers lose their dirt; it takes the station's water (about 10 L a pickup, 20 a dump truck, 30 a semi, 10 a trailer, for a whole wash) and €0.50 a litre from your cash; no water or no cash, no wash.
- Dirt (only for looks): vehicles and what they pull get dirty as they drive, fast off the road, slowly on it, a bit faster with a bulk load; it shows as a brown film and mud spatter, and it is in the save.
- An older save: the station's small tank moves into its water bay; what waited on its shelves goes to the shop's aisle shelves.
- Checks: the station's layout, room and pad; dirt and the car wash (water, cash, a trailer too, nothing without water); the older-save move.

## 0.1.25 · 25 Nov 2026
- The shop's inside, as a showroom: 3 counters along its back wall instead of one pad in the middle, each opening its own part of the shop: VEHICLES + TRAILERS (Vehicles and Trailers tabs), ITEMS, and SELL. In front of them, 4 aisle shelves (1 x 5 tiles each, a wide aisle down the middle from the door) where bought items appear, 20 slots as before; the shelves on the side walls are gone. Goal hints name the counters. Check: each counter opens its own part.
- The tank container rule for every yard but a garage: a power plant, lumberyard, sawmill, quarry, iron mine, crusher, factory and foundry also get a small tank container in the corner by their gate when put down (they still start as construction sites). Each works only with water in the tank containers on its yard and drinks it by what it makes, not by time: 1 L for each thing made (a log, a t of rock, iron ore, sand or gravel, a plank, a bar, a crate or pallet), a power plant 1 L for each t of coal it burns. A yard makes only as much as its water allows: a power plant without water gives no power (its window shows its water and says so), a yard without water takes no power and makes nothing (its status says 'idle: no water in its tank'). Older saves give their yards a tank too. Check added.
- Yards that run on water: a coal mine, a shop, a fuel station and a garage placed from the Yards list are built at once and for free (no more construction sites for them). A coal mine, the shop and the fuel station come with a small tank container in their yard, in the corner by the gate, empty. They work only while the tank containers standing on their yard hold water: a coal mine digs only with water and drinks 1 L for each ton, the shop and the fuel station drink 1 L an in-game hour and are closed without water (no shop window, no fuel window, no refuelling, no fuel loading, no canisters filled). More room for water: put another tank container on the yard, or a bigger one. The coal mine's window shows its water. An older save: its sites of these four are finished and each of the three gets its tank container. Goals and How to play follow (the coal mine goal is now: fill its tank with the pump). Checks rewritten for this; the checks give every yard all the water it wants unless a check is about water.
- New game: no hose on the tap any more; 2 short hoses and a water pump lie on the floor of the house instead, beside the player. The water goal and How to play say so.
- New item: water pump (shop, Items, €300, on the NEW PURCHASES pad). 2 x 1 squares with an arrow on top. A hose (any of the 3) goes on each end, IN at the tail of the arrow and OUT at its head, the other end of each on a hatch of any liquid tank, by clicks like the tap's hose. A click on the pump switches it on or off: it moves 20 L/s from the IN tank to the OUT tank (any liquid, only into an empty tank or one with the same liquid, never over full). A middle-click (or R) turns it a quarter at a time, so the arrow points east, south, west or north. Driving a tank away pulls its hose off; with a hose on it the pump cannot be picked up. A light and a label show whether it is pumping. Checks added.
- Tank containers: the rack check now covers them too.
- Fix: an item set down on the floor of the walk-in shop (a crate, any item) was not drawn, so it seemed to go through the floor. It lay there all along and could be taken back. Check added: an item on the floor of every room is drawn.

## 0.1.24 · 25 Nov 2026
- Tank containers for liquids, in the same 3 sizes: small (2x2, 150 L, €3,500), standard (2x4, 400 L, €6,000), large (2x8, 800 L, €10,500). A liquid tank in a container frame: moved with the crane's cables like the others, filled with the hose on any of its hatches, has a hose rack, and on a flatbed of the rig it is emptied with Space (V picks the flatbed it sits on). In the shop with the containers. Checks: on every flatbed, filled at the tap, emptied on a water site's grate.
- Two more shipping containers: small (2x2, one flatbed place: pickup, small flatbed trailer and up; 5 t, €3,000) and large (2x8, four places: the semi flatbed; 20 t, €9,000). The old one (2x4, two places, 10 t, €5,000) stays. All three in the shop, with an updated description (it said they hold nothing). Checks: every container on every flatbed with room for it.
- Saving under a name that a save already has now saves over that save instead of making a second one with the same name (names match whatever the case; with several, the newest one). Check added.
- New start kit: a pickup with a water tank bed (100 L) and a hitch, and a small bulk trailer, both stored in the garage (was a cargo-bed pickup and a small water tanker). The first goals now fill the pickup's own tank at the tap.
- Fixed: inside the shop, the items you bought could not be taken off its shelves. Since the shop became a walk-in room (0.1.23) the game no longer looked at its shelves under the cursor. A click takes an item off a shelf again, a right-click puts what you hold on a free shelf place (or into a crate on it)
- Added to /check: an item bought waits on the shop's shelf, a click takes it and a right-click puts it back

## 0.1.23 · 24 Nov 2026
- Changed: the shop is walked into like the power plant, the garage and the coal mine: its room is drawn where it stands, with no jump, and you walk in and out through its door (entrance tiles inside and out). Its two shelves and the counter stay; walking onto the counter opens the shop
- Removed: the upgrade pad inside the shop, and the shop's storage (its tab was already hidden). An older save is paid for whatever was still in it
- Changed: the desks and chairs are gone from every building (the 9 production buildings and the garage house). In their place a CONTROL pad lies in the middle of each room: walk onto it and the building's window opens, as the shop's counter does; walk off and it closes. The water bill, the platforms and the vehicles' parts are now at the control pad in the house. An older save's desks and chairs are taken away
- Changed: a new player starts in the house just in front of its control pad, so its window does not open at once
- Added to /check: every building's control pad opens its window, and no desk or chair is left
- Added to /check: walking into the shop and out, the counter opening the shop, no upgrade pad; an old save's shop storage paid out

## 0.1.22 · 24 Nov 2026
- Fixed: walking into the house by the back door moved the player to another spot in the room. You now keep your place, as at the front door
- Changed: the name on the ground at a garage's gate is just the owner's name (GARAGE when it has no owner), no longer "…'s garage"
- Fixed: the hose is three clicks: click the hose to pick it up, click the tap to put it on (you hold its end), click the tanker to connect it. A right-click on the tap puts it on too. With the hose on the tap and empty hands, a click on a liquid tank in reach connects it too
- Changed: a new player starts inside the house of their garage, in the middle of the room, facing the front door (a joining player too)
- Cleaned: 67 pieces of code nothing used any more were taken out (old on-foot loading, a factory dropdown that did nothing, old drawing and layout helpers, unused values); the game is about 7 KB smaller
- Changed: the hose goes only on a hatch of a liquid tank (the round lids along its top), not anywhere on the tanker. A bigger tank has several hatches and every one of them takes the hose; the hose stays on the one it was put on, and its reach is measured to that hatch. The hose rack moved to the back of the tank, on the side away from the fill bar, clear of the hatches, the fill bar and the hitch behind it
- Changed: the hose's free end lies where it is left. Right-click with the end in hand puts it down where you point; a right-click on the connected end takes it off the tank and leaves it there; a click on a lying end takes it again. A tank driven out of reach still snaps the hose off: its end stays where the hatch was
- Fixed: after a construction site was finished, a speck of cargo (like 0.000000000001 L of water) stayed on the vehicle, still counted as its cargo. The last crumbs now come off, and a speck left by any unloading is cleared
- Removed: the bed and hitch code of the desk's parts menu (no longer offered there since 0.1.20)
- Cleaned: the last unused values went too: a counter in the multiplayer connection code that nothing read, and spare values inside the self-checks. A scan now finds nothing unused
- Added to /check: a yard touching two power plants takes from the one with the most coal and switches when the other has more
- Added to /check: the hose only on a hatch, every hatch of a several-hatch tank, its end lying where left and after driving off; no cargo left after a site is finished
- Added to /check: walking in and out by the back door, whichever way the garage is turned

## 0.1.21 · 24 Nov 2026
- Changed: the water pad behind the house is gone. The tap is one tile against the back wall of the house, in its right-hand corner, with the hose coiled beside it; park a tank within the hose's reach of it
- Added: a back door in the middle of the back wall of the house, next to the platforms: walk in and out either way. It has the 2 x 1 entrance tiles inside and outside, like the front door; nothing can be put down on them
- Changed: a garage placed from the Yards list by a player who has no finished garage stands ready at once, for free. With a finished one, a new garage is a construction site as before. So demolishing your only working garage lets you place a ready one again
- Added: a hose rack on every water tanker (the liquid bed of a pickup or dump truck, and the liquid tank trailers), at the back end of the tank. Right-click it with a hose in hand to hang the hose on it, click it to take the hose back. The hose travels with the tanker and is kept in saves
- Added to /check: the first garage standing ready, the hose rack

## 0.1.20 · 24 Nov 2026
- Fixed: the hose lying coiled by the tap (the one a new game starts with) could not be picked up. A click on it, left or right, takes it into your hands and off the tap; it lights up when the cursor is on it
- Changed: a fuel tank is no longer mounted by clicking a vehicle with it in hand. It is fitted at the desk in the house, on a stored vehicle, and only from a tank that sits in the house (on its floor or in a crate there): the Fuel tank row lists just the sizes that are there and fit. The tank is used up, costs nothing more, and brings its fuel with it; the old tank goes to the floor of the house
- Changed: the desk in the house no longer changes beds or hitches. The hitch stays an item, mounted on the back of a vehicle by hand
- Added to /check: fitting a tank from the house (none there, on the floor, in a crate)

## 0.1.19 · 24 Nov 2026
- Changed: on foot everything is done with the mouse. Left click uses or opens what is under the cursor (a desk, a sign, a crate's window, the tap, a seat) or picks up an item; with something in hand it uses it (pour a canister, mount a fuel tank, connect the hose). Right click puts what you hold where you point (the ground, a slot, a crate, a shelf, a pallet, a hitch on a vehicle, the hose on the tap) or, empty-handed, takes what you point at into your hands. Middle click turns a barrier, a sign or a desk, in your hands or on the ground (R still works)
- Changed: you carry one thing at a time; the end of the hose counts
- Changed: Space works only in vehicles. Shop and upgrade pads open when you walk onto them (Esc closes; walk off and back on to open again)
- Changed: the hose: right-click the tap to put it on, click the tap to take its end, click a tank to connect; right-click lets go of the end, right-click the tap again takes the hose off
- Changed: on touch, the big button is the hand (✋) on foot, the action button (␣) in a vehicle; R turns a barrier, sign or desk near you
- Added to /check: the hands (one thing at a time, left and right click, crates, turning)

## 0.1.18 · 24 Nov 2026
- Changed: a player starts with the pickup with a cargo bed and the small water tanker both stored in their garage, on foot next to the platforms. A joining player no longer picks a bed
- Added: a first goal, "Bring out your pickup"

## 0.1.17 · 24 Nov 2026
- Changed: the garage is a 4 x 3 chunk yard with the house in the middle. Vehicles and trailers are stored and brought out on platforms (2 at first, up to 8); what is stored is private, and each takes one of your own slots
- Changed: parts, beds and colours are changed on stored vehicles, at the desk in the house. The garage's goods storage is gone: what an older save had in it is paid out
- Added: a water tap behind the house, with hoses of different lengths to connect a tanker or a tank on a bed, and a water bill (the tap is shut at €100 unpaid)
- Changed: the coal mine, the shop and the fuel station start as construction sites too; they need only water (200, 600 and 400 L)
- Changed: a new game starts with a pickup with a hitch, a small water tanker and the shortest hose
- Added: every player has their own garage, at a random free place near the middle of the map and turned at random. Nobody else gets through its gate; the owner can let players in at the desk (Garage tab). A player who comes back to an older map without one is given one
- Added: more garages from the Yards list, as construction sites (300 L of water, 20 t of gravel, 10 planks). Only the owner or the host can demolish a garage
- Fixed: a joining player could be taken for a returning one and start without a pickup
- Added to /check: the garage, the tap, the water sites and the garages of several players

## 0.1.16 · 24 Nov 2026
- Changed: cash is each player's own, no longer one shared pot. Whoever delivers or sells is paid, whoever clicks pays; a new player starts with nothing. The host's game and saves remember what each player has and give it back when they return (an older save's shared pot goes to whoever loads it). /players shows everyone's cash
- Added: pay another player: click a player within your reach, type an amount, Pay. Both are told; a payment the other game does not confirm within 6 seconds comes back. Only in games played with a code
- Changed: € instead of $
- Fixed: the cash bar jumped about while cash was running up or down and pushed the clock around. It shows whole euros, has a fixed width and changes at most 5 times a second
- Changed: the player's name is typed in the colour window (a new game, or joining one as a new player) and nowhere else: gone from Settings, the main menu and /name
- Fixed: the main menu's 3D background stayed away when the game was opened in a hidden window

## 0.1.15 · 24 Nov 2026
- Changed: new construction sites for every building that starts as one. Only the middle chunk is under construction (foundation, materials, a barrier where the walls will stand), with a board on it that lists every material, how much has come in and how much is still to come; it always reads upright. The yard is packed earth with the trucks' tracks from the gate to the unloading place, and becomes the building's asphalt when it is finished
- Changed: every site has an unloading grate behind the building; what has been delivered lies in its hopper, each material in its colour. Logs and planks are still set down on it with the forklift. The finished power plant keeps its grate, the other buildings get their own pads
- Removed: the four building stages, the mud with its puddles, the banner, cones, tower crane and coal pile of the old sites
- Changed: the foundry needs 25 t of sand (was 20)
- Added to /check: on every site a truck delivers on the grate, and the site and the finished yard are drawn

## 0.1.14 · 24 Nov 2026
- Added: every yard that gets power lights all its pillars and gate posts, the pillars a neighbour's corner makes along its wall too, whatever its own main switch says. A power plant's pillars along a wall are lit while both corner switches of that wall are on; its corners and gate go by their switches as before
- Fixed: the power plants after the first had only the main switch; the 4 corner levers and the gate lever are back in every one
- Fixed: the crumbs around the grate of a further power plant, and the pipe of a further coal mine, were wood-coloured; they are coal
- Fixed: walking up-right or down-left did not swing the arms. The swing goes by the distance walked now, the same in every direction, for other players too
- Added to /check: every lever of a second power plant switches that plant only; the pillars lit on powered and unpowered yards; the arm swing in all 8 directions

## 0.1.13 · 24 Nov 2026
- Changed: a power plant gives power only to the yards that touch its wall. Where the two walls meet stands a shared pillar: at a corner of the plant it is live while that corner's switch is on, along a wall while both corner switches of that wall are on. One live pillar is enough; power does not go on from yard to yard. The corner switches work the lamp and the power together, the gate switch only its lamps. In older saves a yard that touches no power plant stands still until one is built against it
- Added: any number of power plants (Yards list), each its own construction site with its own coal, main switch, corner switches, desk, sign and unloading grate, kept in saves and shared in multiplayer. A yard burns the coal of the plant that feeds it; of several, the one with the most coal
- Changed: a plant's control desk lists the yards that touch it, and which switches each still needs; a building without power says why (no plant touches it, its switches are off, the plant is off, out of coal or not built)
- Changed: goals, the arrow, the help and the messages work with any power plant; the /test worlds have four, so every yard that needs power has it
- Changed: where two yards meet there is one pillar across both walls, no L up the neighbour's wall, and no second post where a gate begins right at a neighbour's corner
- Fixed: what had been delivered to a construction site could be missing from the save once that building had been demolished and built again
- Added to /check: power through corner and wall pillars (the plant turned all 4 ways), coal burnt at the right plant, several power plants (site, desk, sign, grate, save, host)

## 0.1.12 · 24 Nov 2026
- Changed: the built power plant has an unloading grate in the ground instead of the painted pad: a concrete collar with yellow and black ends, a steel frame and bars over a hopper, where the stored coal is seen, more of it the fuller the store is. Unloading works as before, in the same place; the construction site keeps its pad
- Changed: in the colour window a click only selects the colour (white ring and tick), and the new Confirm button takes it. The colour picked last time is selected to begin with
- Fixed: the colour window of a new game was hidden behind the main menu's new background
- tools/check.py presses the new Confirm button

## 0.1.11 · 24 Nov 2026
- Fixed: walking into a building that is turned (a coal mine set down with R, for example) made the view jump: the camera kept its offset from the player without turning it with the room. The view now stays put however the building is turned
- Added: Settings → General → Saving: how often to autosave (off, every minute, 2, 5 or 10 minutes; every minute as before). Off also means no autosave when the page closes or when you quit to the menu
- Changed: one autosave only: "Before the last autosave" is gone (the old copy is deleted from the browser)
- Changed: the main menu no longer shows a running new game behind it, but a drawn 3D scene of the game: a coal mine with its headframe and pipe pouring coal into a dump truck, the power plant with smoking stacks, a pickup with its trailer driving along the road, the garage, trees and a dusk sky. It fits wide and tall screens, and stands still with "Lighter graphics"
- Added to /check: the autosave setting (with off) and a single autosave in the load list; the menu's 3D background draws
- Added: /test <world> puts a whole test world in place of the map, alone only: /test full (the old map: every building built and switched on along one street, the coal mine full, $100,000), /test haul (the same, and you in a dump truck under the coal mine's pipe, a pickup with a small bulk trailer next to it), /test crane (the same, and the crane kit at the garage). /test alone lists them. Autosave is off from then on, so your saves are untouched: reload the page to get your game back
- Added to /check: each test world sets every building down built along its street with autosave off, and /test haul puts the dump truck under the pipe
- Changed: people are smaller: the player and the other players span one square, arms and hands included (they were 1.4), and fit in a vehicle's seat
- Fixed: the player on foot was drawn on top of a crane's boom; he now walks under it (in the crane's cab he is still drawn on top)
- Added to /check: a person spans one square, and a player on foot is drawn before (under) a crane's boom
- Added to /check: walking into a coal mine turned each of the 4 ways moves neither the player nor the view by more than a normal step

## 0.1.10 · 19 Nov 2026
- Changed: a new game starts on an empty map: no roads and no buildings, only the garage in the top-left corner (chunk 0,0, gate south) with your pickup. You build the rest from the map's Build tab: roads with Roads, buildings with Yards (the power plant and the other production buildings start as construction sites; the shop and the fuel station are built at once). Saved games keep their map
- Changed: the first goal is now "Build a coal mine"; the goals that need the power plant, the fuel station or the shop say to build it first when there is none
- Changed: /check sets every building down where the old start had them for its run (your game is put back afterwards), so every building is still checked
- Added to tools/check.py: a new game starts with only the garage at 0,0 and no roads
- Changed: the Yards tool no longer moves buildings. Its list has one card per kind of building: pick one and click the map to build a new one there (R turns it). Coal mine can always be built, as many as you like; the other kinds can only stand once for now, so their card works only after the one on the map is demolished ("built (one only)"). The separate "New coal mine" card is gone. In a shared game the host refuses to move a building that stands
- Fixed: new coal mines had a thin fence instead of the thick concrete yard walls every other yard has
- Fixed: only the first coal mine got its storage sign. Every coal mine now has one, against the back wall of its yard in line with its pipe (a new game's first mine too; a sign already standing in a saved game stays where it is). Demolishing a building takes its sign away; a new one gets a new sign
- Added to /check: every coal mine has the thick walls and its sign at the back wall in line with its pipe
- Added to /check: the Yards list has one card per kind, the coal mine card builds a new mine and leaves the others where they are, and a standing building cannot be picked or moved
- Fixed: the first coal mine, demolished and placed again with the Yards tool, came back with its building and pipe away from its lot (the building stood on the grass where the mine used to be). Resetting a demolished building also reset its link to its place on the map. A game this happened in comes right when it is loaded again
- Added to /check: the first mine demolished and placed again has its building, lot and pipe together

## 0.1.9 · 19 Nov 2026
- Changed: no storage is global any more: every store belongs to its building. The sawmill's count of sawn planks is the sawmill's own, the garage storage (coal, logs, fuel) is the garage's and the shop storage is the shop's, so a later second copy of a building gets its own. Saves keep the same names, so old saves load unchanged
- Fixed: the garage's storage upgrades (room for 50 → 100 → … of coal, logs, fuel) were not saved or shared with the other players; they are now, like the shop's
- Added to /check: every building's own stores (sawmill planks, garage and shop storage and their room) come back from a save
- Changed: the coal mine is ready for more than one. Every coal mine has its own store, digging, main switch, levels, desk and desk window, pipe and housing, lot (with its own name on the wall: COAL MINE 2) and room (what is put down on its floor stays in it). Each pipe pours from its own mine. A new copy is saved and shared with the other players as a map step, with its stores; old saves have the one mine as before. How a player gets a second mine (what it costs, where) is not decided yet
- Changed: Demolish removes a building for good: its stock, upgrades and whatever lay on its room floor are gone (vehicles and things standing in its lot stay). It no longer goes back to the Yards list to be moved again
- Added: the Yards list (Build tab on the map) has a "New coal mine" card: pick it and click the map to place a new, empty coal mine (as many as you like, wherever there is room; a road to its gate is up to you). A demolished one-of-a-kind building shows as "New power plant", "New garage"… and is placed the same way
- Changed: saves keep every building's place and turn, and every building's stores. Before, places were only rebuilt from the list of map changes, so a step that failed on loading could lose a building
- Changed: in a shared game, a guest who sets a building down or places a new coal mine asks the host: the host checks it against its own map and picks the new mine's name, so two players can never make the same mine or put two buildings on one place. If the place is taken, the guest is told
- Changed: the first goal is now "Get coal from a coal mine" (any coal mine). The arrow that pointed from the player to the next goal is gone; goals will be reworked once every building can have copies
- Changed: at night there is no glow round the player, the other players or a vehicle's cab any more: only headlights, tail and reversing lamps, the lamp over each building's entrance and a crane's work light
- Added to /check: unloading takes only the cargo space selected with V; every building's place and turn is in the save; a demolished mine is gone from the Yards list with its store and room floor; the host refuses a second mine on the same place and never repeats a name; a demolished mine comes back new and empty; a save puts a mine back where it stood without checking the place again
- Changed: /tp knows every coal mine by its own name: /tp mine1, /tp mine2… (the other buildings by their name without spaces: /tp powerplant, /tp garage). Each coal mine's desk window shows its name
- Changed: in a shared game a guest's map message waits for the host: "Asking the host…", then "placed" or "demolished" once the host has done it, or why not
- Changed: the dark coal dust on the ground under the spout is drawn at every coal mine (it was only at the first)
- Added to /check: /tp mine1 and /tp mine2 go to each mine's door and the desk window shows its name; a guest hears "placed" only once the host has placed it
- Added: test panel: "Add a coal mine" puts a new coal mine on the nearest free place. The start map has no free place, so it takes up the roads on the nearest place that has only roads on it
- Added to /check: a second coal mine is added and drawn; each mine digs into its own store; a pipe pours from its own mine; its room, main switch and desk are its own; what lies on its floor stays in its room; it is saved with its place and stores

## 0.1.8 · 19 Nov 2026
- Fixed: the crane's cables over a container on a flatbed (a dump truck's bed or a flatbed trailer) could take the truck or trailer under it instead of the container. They chose by distance to each thing's reference point (a truck's rear axle often lies right under its container). Now the cables take what is on top first (a container on a flatbed, a vehicle on a ramp deck, an attachment on a pallet or a bed), then the nearest by its middle. The yellow mark shows the same choice
- Fixed: a crane could lift a truck with a container still on its flatbed. Now it says to unload the flatbed first
- Added to /check: the cables over a container on every kind of flatbed take the container
- Fixed: a load filled slowly (a truck waiting at the mine while it digs) stopped at 4.99 t of 5: the game called a load full within 0.01 t of full and took nothing more. Loads now fill to exactly their capacity, and every bit the mine digs while you hold Space goes onto the truck. The same for loading logs, rock, iron ore, sand, gravel and fuel, from the garage storage, and for the crusher's and foundry's stores
- Changed: the coal mine has no loading pad any more: a pipe runs out of the middle of the building's back wall to the middle of the chunk behind it, and ends in a round spout showing the coal icon. Park so a cargo space is under the spout and hold Space: coal pours into whichever of your rig's cargo spaces is under it, the truck's own bed or a trailer (no need to select it with V). The spout's rim is green while coal pours, amber when the mine has coal to give, grey when it is empty. The crane's bulk container loads under it too. The other loading pads (quarry, iron mine, crusher) stay as they are for now
- Changed: G empties only the selected part of the rig (V selects it): the truck itself, or one trailer. Its cargo, the items in its slots and the pallets on its flatbed (and, for the truck, on its forks) are gone; the rest of the rig keeps its load. Before, G emptied the whole rig
- Added to /check: G empties only the selected truck or trailer
- Changed: the coal pipe is redrawn: it comes out of a 1 x 2 steel housing on the middle of the mine's back wall (part of the building, so it is solid: you and vehicles stop against it), with the drive motor on its lid and hazard stripes on its face. The chute is round with a shine, bolted in lengths with fittings, and ends in a hooded spout
- Changed: the small trailers (bulk, log, fuel, flatbed, liquid tanker) are the size of the pickup's bed: 2.4 units long and 2 wide (they were 3 x 1.8), with a slightly shorter drawbar, so a pickup and its trailer look like a pair and a pallet fills the small flatbed trailer like it fills the pickup's flatbed. Their loads are unchanged. The small ramp trailer keeps its 3-unit deck so an ATV or a forklift still fits on it; only its width changed
- Changed: the label on the coal pipe: small dark COAL lettering between the last two fittings before the spout, read along the pipe; however the mine is turned it never reads upside down
- Added: the coal mine's control desk has two switches for the pipe, green when on and red when off: "Show icon on pipe" (off, the spout's mouth is the dark inside of the hood) and "Show text on pipe". Saved with the game and shared with the other players
- Changed: the coal pipe turns see-through (it fades to about a third) while a vehicle or trailer is under any part of it, so you can see what you drive, and fades back when it leaves
- Added to /check: under the coal pipe only the cargo space under the spout is loaded, and nothing loads with no cargo space under it
- Changed: at night the nine buildings no longer glow all over: outside, only a warm lamp over the entrance lights the ground in front of the door; inside, the room is always fully lit
- Changed: vehicle lamps at the back are on every unit: with the lights on, the truck and each trailer it pulls show red tail lamps (not only the last trailer); backing up, all of them show white reversing lamps. A truck's back that a semi-trailer lies over shows none. Reversing lamps now only glow, like tail lamps: only the headlights throw a beam
- Added to /check: every vehicle kind's head, tail and reversing lamps, and the lamps at every back with a trailer on its hitch
- Changed: the coal mine desk's first screen shows the coal in store in figures (12.7 / 50 t) with the bar under it across the whole screen, without the coal icon
- Changed: the coal mine desk's second screen: the rails are split into 10 sections, one per tenth of a ton, and the coal cart stands in the section of the first decimal of the coal in store (12.7 t: the 8th section). It steps along as the mine digs and reaches the end as each ton is done; it stands still when the mine is off or full
- Changed: the control desks no longer have a switch. Every desk window shows the building's status instead, with a lamp (green running, amber on but idle or without power, red off) and a note that the main lever on the room's back wall switches it. The goal hints no longer send you to the desk to switch a building on
- Added to /check: every vehicle that carries coal fills to exactly its capacity, from a full mine (at 60, 144 and uneven frames a second) and from an empty mine digging while it waits

## 0.1.7 · 19 Nov 2026
- Added: /check in the chat checks the whole game: every building (built, walked into and out of, main switch thrown, desk window opened), every vehicle kind (put down and driven), every trailer and item, a coal run from the mine to the power plant, every window, every settings tab and a save written and read back. It reads the game's own lists, so whatever is added to them is checked from then on. Alone, your game is put back exactly as it was afterwards; with other players here, only the checks that change nothing run
- Added: /checklist in the chat opens a window with everything /check checks (191 checks today, by group: tap a group to see them), read from the same lists, and the things it does not check yet, so the check can be extended. It changes nothing in the game; a button runs /check
- Added: tools/check.py runs the same check in a test browser before every push, and loads every save kept in tools/saves/ (one per version, so a change that breaks old saves is caught)

## 0.1.6 · 19 Nov 2026
- Changed: every building is 14 x 14 squares like the power plant and the coal mine: the lumberyard, sawmill, quarry, iron mine, crusher, factory and foundry, and their construction sites. Each grew towards its back, over the spot where its (hidden) readout board stood
- Changed: their roofs are laid out for the square shape: same look and materials, the skylights, vents, ducts, cyclones, chimneys and the rest spread over the whole roof
- Changed: you walk in and out of all of them as in the power plant: one entrance in the middle of the front wall, the room drawn on the map, things can be put down on the floor. Their shelves, boards and upgrade / control pads are gone; anything that lay on a shelf is put on the room's floor
- Added: a control desk and chair in each. Space on the desk opens the building's window (the factory and foundry: Control panel and Upgrades tabs). Screen 1 shows the main store, screen 2 a lamp: green running, amber on but no power, red off
- Added: each has one main switch (2 squares) in the middle of its back wall, as in the coal mine: it is the building's on/off switch. The power plant keeps its 6 levers and yard lamps
- Changed: each room has its own floor, painted as one piece in the building's material (boards, stone flags, tiles or concrete)
- Fixed: the grass and the ground of the lots showed a checkerboard of slightly different squares, one per map tile; they are now one even colour
- Changed: the Settings page is split into tabs: General (your name, camera), Sound, Display, Controls (touch and the list of controls) and Keys. It opens on the tab you last used
- Changed: the 9 sound sliders are now 3: Vehicles and work (engines, machines, loading and unloading, horn and reversing beeper), Game (money, buttons and doors, goals, chat) and World and music (wind, birds, crickets, music), under the main volume and Mute all. Settings from before keep the loudest of their old sliders in each group

## 0.1.5 · 19 Nov 2026
- Changed: the coal mine is rebuilt like the power plant: 14 x 14 squares, centred in its lot, with one entrance in the middle and a walk-in room you see into
- Changed: new coal mine roof (winding-engine house, headframe with its ropes, coal bunker) and floor (dark concrete, coal dust, tread plates, hazard stripes)
- Added: the coal mine's main switch in the middle of its back wall; off, it digs no coal
- Added: the coal mine's own control desk and chair. Space on the desk opens the mine's window (coal store, switch, upgrades); its screens show the coal store and a coal cart running while it digs
- Changed: a new game starts with the coal mine switched off and empty. New first goal: switch the coal mine on. Older saves keep their mine digging
- Changed: the horn is a truck air horn that sounds as long as H (or the horn button) is held, and other players hear it, quieter the farther away
- Changed: the squares in reach show inside rooms while you hold an item, as outdoors
- Fixed: passengers could use the horn and the lights; a passenger getting out turned the lights off

## 0.1.4 · 18 Nov 2026
- Changed: you walk in and out of the power plant. The room is drawn over the building with the map all round it, the camera stays on you and there is no jump at the door; other players see the roof from outside and each other inside
- Changed: the power plant room is emptied, with a new concrete floor and one entrance in the middle of the south wall, marked by entrance tiles inside and out
- Added: 6 levers on the power plant's back wall: 4 for the yard's corner pillars, 1 for the 2 gate pillars and the main power lever, which turns everything off. Click one in reach to throw it. They follow the building when it is turned
- Added: lamps on the power plant yard's pillars, lit by their levers while the plant gives power (for testing)
- Added: a control desk (2 x 1) and a chair you can carry and put down. The chair sits in the middle of the desk's long side when put down against it. Space on the desk opens the power plant's window, and the desk lights up when Space would open it. Its 2 screens show the coal store and the yard's lamps (green on, amber no power, red off)
- Added: icons for 14 cargoes, used on pads, in load readouts and on signs
- Added: signs you can carry: a bar sign and a number sign, $60 each in the shop. A sign shows the chosen cargo's store in the yard it stands in (on a site: what has come in), and an out-of-order icon outside any yard. Space on a sign picks what it shows. Every yard starts with one bar sign by its gate
- Changed: items can be put down on the power plant's floor (not on the entrance or the levers); cones, barriers and the desk block you there as outdoors
- Changed: other players' names only show while they are on foot
- Fixed: things inside the power plant could not be picked up
- Fixed: stepping out of the power plant and straight back in was blocked
- Fixed: the power plant's roof went missing after zooming inside; two reach rings showed inside
- Fixed: the player could walk partly into the power plant's walls in the corners

## 0.1.3 · 18 Nov 2026
- Added: saves work across versions. A save is brought up to date when loaded; damaged parts and things the game no longer has are left out instead of breaking the load
- Added: a save from a newer version loads with a warning and is marked in the save list; if a save cannot be loaded, a new map starts and the save stays untouched
- Fixed: saves from 0.1.1 on the bigger power plant: anything that now stands inside a building is moved just outside its nearest wall

## 0.1.2 · 18 Nov 2026
- Fixed: lag on big screens. The streets were drawn from scratch every frame; they are now painted once into the cached ground and only repainted when a street changes
- Changed: the power plant is 14 x 14 squares, centred on the middle chunk of its lot, with a roof laid out for the square shape; its room inside is 14 x 14 too
- Changed: the buildings' readout boards are hidden for now, while the buildings are reworked
- Added: a players list kept with the save. /players opens a window of everyone who has been on the map, where the host can kick, ban or remove a player
- Fixed: a player who joins again no longer gets another starting pickup; they come back on foot where they left
- Added: other players' names above them, also while they drive, drawn over roofs and in the dark
- Added: hovering a vehicle's seats shows the other players sitting in them

## 0.1.1 · 18 Nov 2026
- Fixed: static in the sound. The looping noise behind the wind, engines and machines clicked every time it went round; it now loops seamlessly
- Changed: wind darker and quieter; door, starter and engine stop with less hiss
- Fixed: lag from sound. Sound settings are only sent to the audio when they change, and sounds at rest are switched off until needed

## 0.1.0 · 18 Nov 2026
Version numbering starts here, with everything built so far:
- Hauling coal and building the chain of buildings, on a top-down map with thick coloured walls on every lot
- Vehicles: truck and semi, dump truck, flatbed, crane (with cab view, tools and feet), forklift; traffic barriers
- Day (15 minutes) and night (5 minutes); lights on L, white reversing lamps, crane hook work light
- Camera views on TAB; minimap with optional coordinates
- Main menu, Esc menu, settings (controls, sound channels, touch), saves with names and pictures in the browser's database
- Multiplayer by 5-letter code, chat with commands
- Sounds, all made by the game's own code (no recordings): an engine for each vehicle (diesels, petrol car, ATV, forklift), engine start and stop, low fuel and out of fuel, bumps and crashes, brakes and air brakes, footsteps, off-road rumble, reversing beeper, horn on H, lights on and off, crane hydraulics and tools, hitching, lifting, winching, dumping, buildings at work, wind, birds, crickets, dusk and dawn, building and demolishing, money, goals, saving, players joining and leaving, quiet music
- PC first, phones supported (joystick where you touch, button arc)
