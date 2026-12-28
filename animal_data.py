
def animal(name, clues, hints, aliases=None):
    return {"name": name, "aliases": aliases or [], "clues": clues, "hints": hints}


ANIMALS = {
    "easy": [
        animal("Cat", [
            "It has sharp claws that help it climb.",
            "It uses its whiskers to feel things around it.",
            "It can see well in low light.",
            "It cleans its fur by licking it.",
            "It makes a soft sound called purring when it feels happy.",
        ], [
            "It says \"Meow\" and often chases mice. 🐱",
            "It is a popular pet that likes sitting in warm places.",
        ], ["kitten"]),

        animal("Dog", [
            "It uses its strong sense of smell to find things.",
            "It pants with its tongue out when it gets hot.",
            "It can learn commands like sit and stay.",
            "It often barks to warn people about strangers.",
            "It wags its tail when it is excited or happy.",
        ], [
            "It says \"Woof woof\" and loves playing fetch. 🦴",
            "It is often called man's best friend.",
        ], ["puppy"]),

        animal("Lion", [
            "The male has a thick mane around its head.",
            "It lives with its family in a group called a pride.",
            "It has powerful paws and sharp claws.",
            "It hunts animals such as zebras and antelopes.",
            "It makes a very loud roar.",
        ], [
            "The male has a large mane and a loud roar. 👑",
            "Simba from The Lion King is one.",
        ]),

        animal("Elephant", [
            "It uses its long trunk to pick up food and drink water.",
            "It has large ears that help it cool down.",
            "It uses its tusks to dig and move objects.",
            "It can spray water and dust onto its body.",
            "It is the largest land animal alive today.",
        ], [
            "It has a long trunk and very large ears. 🐘",
            "Dumbo is a famous cartoon one.",
        ]),

        animal("Rabbit", [
            "It has two long ears that can turn toward sounds.",
            "Its strong back legs help it make big jumps.",
            "Its front teeth keep growing throughout its life.",
            "It eats grass, leaves, and other plants.",
            "It has a short, fluffy tail.",
        ], [
            "It hops around and is often shown eating carrots. 🥕",
            "Bugs Bunny is a famous cartoon one.",
        ], ["bunny"]),

        animal("Penguin", [
            "It is a bird, but its wings are shaped like flippers.",
            "It uses its flippers to swim underwater.",
            "Its feathers are black on the back and white on the front.",
            "It walks with short steps and often slides on its belly.",
            "Many kinds live in very cold places near the sea.",
        ], [
            "It is a black-and-white bird that swims but cannot fly. ❄️",
            "The movie Happy Feet is about this kind of bird.",
        ]),

        animal("Giraffe", [
            "It has a very long neck to reach leaves high in trees.",
            "Its coat has a pattern of brown patches.",
            "It has a long, dark tongue for pulling leaves from branches.",
            "It has two small horn-like parts on top of its head.",
            "It is the tallest living land animal.",
        ], [
            "It has a very long neck and a spotted coat. 🦒",
            "It eats leaves from the tops of trees.",
        ]),

        animal("Zebra", [
            "Its body has black and white stripes.",
            "Each zebra has its own different stripe pattern.",
            "It eats grass on open African plains.",
            "It has a mane that stands upright along its neck.",
            "It is related to horses and donkeys.",
        ], [
            "It looks like a horse wearing black-and-white stripes. 🦓",
            "Marty from Madagascar is one.",
        ]),

        animal("Monkey", [
            "Many kinds use their hands to hold food.",
            "Some kinds use their tails to hold onto branches.",
            "It can climb trees using its arms and legs.",
            "It uses calls and sounds to communicate with its group.",
            "Many kinds eat fruit, leaves, seeds, and insects.",
        ], [
            "It is a clever animal often seen climbing trees. 🍌",
            "Curious George is a famous cartoon one.",
        ]),

        animal("Bear", [
            "It has a large body, thick fur, and strong legs.",
            "It has a very good sense of smell.",
            "Many kinds eat both plants and other animals.",
            "Some kinds sleep for long periods during winter.",
            "It can stand on its back legs to look around.",
        ], [
            "It is a large, furry animal often shown with honey. 🍯",
            "Winnie the Pooh is a famous cartoon one.",
        ]),

        animal("Tiger", [
            "Its orange fur has black stripes.",
            "It has stripes on its skin as well as its fur.",
            "It has sharp teeth and strong front legs.",
            "It is a good swimmer and often likes water.",
            "It is the largest member of the cat family.",
        ], [
            "It is a large wild cat with orange fur and black stripes. 🐅",
            "Shere Khan from The Jungle Book is one.",
        ]),

        animal("Dolphin", [
            "It breathes air through a hole on top of its head.",
            "It uses clicks and sounds to communicate.",
            "It uses sound echoes to find food underwater.",
            "It has a smooth body and two side flippers.",
            "It is a mammal that gives birth to live babies.",
        ], [
            "It is a smart sea mammal that jumps out of the water. 🌊",
            "It has a curved mouth that often looks like a smile.",
        ]),

        animal("Horse", [
            "It has a long face and a mane on its neck.",
            "Its hard feet are called hooves.",
            "People may put metal shoes on its hooves.",
            "Its baby is called a foal.",
            "It can run fast and is often ridden by people.",
        ], [
            "People ride it using a saddle. 🏇",
            "It says \"Neigh\" and is often kept on farms.",
        ]),

        animal("Cow", [
            "It has a large body and usually eats grass.",
            "It has a wide nose and a long tail.",
            "A female can produce milk for her baby.",
            "Its baby is called a calf.",
            "It makes a sound like \"Moo\".",
        ], [
            "It is a farm animal that gives us milk. 🐄",
            "Its milk can be used to make cheese and yogurt.",
        ], ["cattle"]),

        animal("Sheep", [
            "Its body is covered with thick wool.",
            "People cut its wool to make clothes and blankets.",
            "It eats grass and other plants.",
            "Its baby is called a lamb.",
            "It makes a sound like \"Baa\".",
        ], [
            "It is a farm animal with a thick woolly coat. 🐑",
            "Its wool can be used to make warm sweaters.",
        ]),
    ],

    "medium": [
        animal("Kangaroo", [
            "It moves by making strong jumps with its back legs.",
            "It uses its thick tail to balance its body.",
            "The female has a pouch on her belly for her baby.",
            "Its baby is called a joey.",
            "It is a famous animal from Australia.",
        ], [
            "It carries its baby in a pouch and jumps on two legs. 🦘",
            "You can often see it on pictures of Australia.",
        ]),

        animal("Flamingo", [
            "It has long, thin legs and a long curved neck.",
            "It often stands on one leg while resting.",
            "It uses its curved bill to filter food from water.",
            "Its feathers become pink because of food it eats.",
            "It often lives in groups near shallow lakes.",
        ], [
            "It is a tall pink bird with long legs. 🦩",
            "It often stands on one leg in shallow water.",
        ]),

        animal("Owl", [
            "Its large eyes face forward on its round face.",
            "It can turn its head much farther than people can.",
            "Its soft feathers help it fly quietly.",
            "Many kinds hunt mice and other small animals at night.",
            "It has sharp claws called talons.",
        ], [
            "It is a bird that often hunts at night and says \"Hoo\". 🌙",
            "Hedwig from Harry Potter is one.",
        ]),

        animal("Fox", [
            "It has a pointed nose and large, upright ears.",
            "Its thick bushy tail is often called a brush.",
            "It uses its sharp hearing to find small animals.",
            "It often hunts rabbits, mice, and other small animals.",
            "Its home is called a den.",
        ], [
            "It is often orange with a thick, bushy tail. 🦊",
            "Nick Wilde from Zootopia is one.",
        ]),

        animal("Camel", [
            "It has one or two humps on its back.",
            "Its long eyelashes help keep sand away from its eyes.",
            "Its wide feet help it walk on soft sand.",
            "It can close its nostrils during dusty sandstorms.",
            "People use it to travel and carry loads in deserts.",
        ], [
            "It has humps on its back and wide feet for walking on sand. 🐪",
            "It is often called the ship of the desert.",
        ]),

        animal("Koala", [
            "It spends most of its time sitting in eucalyptus trees.",
            "It eats mainly eucalyptus leaves.",
            "It has large, fluffy ears and a big dark nose.",
            "It has strong claws that help it climb tree trunks.",
            "Its baby stays in its mother's pouch when it is very young.",
        ], [
            "It is a grey Australian animal that eats eucalyptus leaves. 🌿",
            "It is often seen holding onto a tree trunk.",
        ]),

        animal("Panda", [
            "It has black fur around its eyes, ears, and legs.",
            "It eats bamboo for most of its food.",
            "It has strong jaws for chewing hard bamboo.",
            "It has an extra wrist bone that helps it hold bamboo.",
            "It is a bear that lives in mountain forests in China.",
        ], [
            "It is a black-and-white bear that loves bamboo. 🎋",
            "Po from Kung Fu Panda is one.",
        ], ["giant panda"]),

        animal("Wolf", [
            "It has a thick coat of fur and a long bushy tail.",
            "It uses howls to communicate with other members of its group.",
            "It often hunts together with its pack.",
            "It has strong jaws and sharp teeth.",
            "It is a wild animal closely related to domestic dogs.",
        ], [
            "It is a wild dog-like animal that howls with its pack. 🌕",
            "It is the animal in the story of Little Red Riding Hood.",
        ]),

        animal("Eagle", [
            "It has a strong, hooked beak for tearing food.",
            "Its feet have long, sharp claws called talons.",
            "It has very sharp eyesight for spotting prey.",
            "It builds large nests high in trees or on cliffs.",
            "It is a large bird of prey.",
        ], [
            "It is a powerful bird with a hooked beak and sharp talons. 🦅",
            "The eagle appears on Egypt's coat of arms.",
        ]),

        animal("Crocodile", [
            "It has a long body covered with hard, bumpy scales.",
            "Its eyes and nostrils are near the top of its head.",
            "It uses its powerful tail to swim.",
            "It has strong jaws filled with sharp teeth.",
            "It can stay almost completely underwater while waiting for prey.",
        ], [
            "It is a large reptile with a long snout and strong jaws. 🐊",
            "The ancient Egyptian god Sobek was shown with its head.",
        ]),

        animal("Octopus", [
            "It has eight arms covered with suckers.",
            "It can change the color and pattern of its skin.",
            "It can release a cloud of ink to help it escape.",
            "It has three hearts and blue blood.",
            "It can squeeze through small spaces because it has no bones.",
        ], [
            "It is a sea animal with eight arms. 🐙",
            "It can squirt ink when it feels threatened.",
        ]),

        animal("Seal", [
            "It has flippers instead of feet for swimming.",
            "It has a layer of fat under its skin to keep warm.",
            "Its whiskers help it sense movement in the water.",
            "It comes onto land or ice to rest.",
            "It eats fish and other sea animals.",
        ], [
            "It is a sea mammal with flippers and long whiskers. 🦭",
            "You may see it resting on rocks or ice.",
        ]),

        animal("Peacock", [
            "The male has very long, colorful tail feathers.",
            "Its tail feathers have round marks that look like eyes.",
            "It spreads its tail like a large fan.",
            "It has a small crest of feathers on its head.",
            "It is a large bird native to South Asia.",
        ], [
            "It is a colorful bird famous for its huge fan-shaped tail. 🦚",
            "The male shows its bright feathers during courtship.",
        ], ["peafowl"]),

        animal("Squirrel", [
            "It has a large, bushy tail.",
            "It uses its sharp claws to climb trees.",
            "It holds nuts and seeds with its front paws while eating.",
            "It often hides food in the ground for later.",
            "It can run along branches and jump between trees.",
        ], [
            "It is a small tree-climbing animal that collects nuts. 🌰",
            "It has a bushy tail and often eats acorns.",
        ]),

        animal("Hedgehog", [
            "Its back is covered with short, sharp spines.",
            "It rolls into a tight ball when it feels threatened.",
            "It has a pointed nose that helps it search for food.",
            "It often eats insects, worms, and other small creatures.",
            "It usually looks for food at night.",
        ], [
            "It is a small animal with a back full of spines. 🦔",
            "When scared, it curls into a prickly ball.",
        ]),
    ],

    "hard": [
        animal("Platypus", [
            "It has a flat bill that looks like a duck's bill.",
            "Its feet are webbed, which helps it swim.",
            "It has a flat, wide tail.",
            "The female lays eggs instead of giving birth to live babies.",
            "It lives in rivers and streams in eastern Australia.",
        ], [
            "It is an Australian animal with a duck-like bill. 🥚",
            "It has webbed feet, a flat tail, and lays eggs.",
        ], ["duck billed platypus"]),

        animal("Chameleon", [
            "Its eyes can move in different directions at the same time.",
            "It catches insects with a very long, sticky tongue.",
            "Its feet are shaped to grip branches.",
            "It can change its skin color for communication and temperature control.",
            "It can move each eye separately to look around.",
        ], [
            "It is a lizard known for changing its skin color. 🎨",
            "It catches insects with a long, sticky tongue.",
        ]),

        animal("Armadillo", [
            "Its body is covered with hard plates that act like armor.",
            "It uses its strong claws to dig for food.",
            "It often eats insects such as ants and termites.",
            "Some kinds can roll their bodies into a ball.",
            "It is found mainly in Central and South America.",
        ], [
            "It is a small mammal with a hard, armored body. 🛡️",
            "It digs with strong claws and some kinds can roll up.",
        ]),

        animal("Meerkat", [
            "It has dark patches around its eyes.",
            "It often stands upright on its back legs to look for danger.",
            "One member of the group may watch while others search for food.",
            "It digs underground tunnels where the group can hide.",
            "It lives in dry areas of southern Africa.",
        ], [
            "It is a small animal that often stands upright like a lookout. 👀",
            "Timon from The Lion King is one.",
        ]),

        animal("Sloth", [
            "It has long, curved claws that help it hang from branches.",
            "It spends most of its life hanging upside down in trees.",
            "It moves very slowly to save energy.",
            "Green algae can grow in its thick fur.",
            "It lives in the forests of Central and South America.",
        ], [
            "It is a slow-moving animal that hangs from tree branches. 🦥",
            "Flash from Zootopia is a famous cartoon example.",
        ]),

        animal("Porcupine", [
            "Its body is covered with sharp quills.",
            "It raises its quills when it feels threatened.",
            "It uses its strong teeth to chew bark, roots, and plants.",
            "It is a rodent, like a mouse or a beaver.",
            "Its quills can come loose when they touch another animal.",
        ], [
            "It is a rodent covered with sharp protective quills. 🦔",
            "Its sharp quills help protect it from enemies.",
        ]),

        animal("Narwhal", [
            "It is a whale that lives in cold Arctic waters.",
            "The male usually has one long, twisted tooth.",
            "It uses clicks and whistles to communicate underwater.",
            "It has no dorsal fin on its back.",
            "It swims under sea ice and comes up through openings to breathe.",
        ], [
            "It is an Arctic whale with a long, spiral tooth. 🦄",
            "People sometimes call it the unicorn of the sea.",
        ]),

        animal("Axolotl", [
            "It has feathery gills on both sides of its head.",
            "It keeps its young-looking features even as an adult.",
            "It can regrow lost legs and parts of some organs.",
            "It lives in freshwater lakes and canals near Mexico City.",
            "It is a type of salamander.",
        ], [
            "It is a water animal with feathery gills outside its head. 🌊",
            "It can grow back a lost leg.",
        ]),

        animal("Pangolin", [
            "Its body is covered with hard scales made of keratin.",
            "It rolls into a tight ball when it is in danger.",
            "It uses a long, sticky tongue to catch ants and termites.",
            "It has no teeth and swallows small stones to help grind food.",
            "It is the only mammal covered in large protective scales.",
        ], [
            "It is a mammal with scales that eats ants and termites. 🐜",
            "When scared, it rolls into a ball for protection.",
        ]),

        animal("Wombat", [
            "It is a strong Australian animal that digs underground homes.",
            "It has short, powerful legs and strong claws for digging.",
            "Its pouch opens toward its back legs.",
            "It has a hard, thick bottom that helps protect it in its burrow.",
            "It produces droppings shaped like small cubes.",
        ], [
            "It is a stocky Australian animal that digs burrows. 🇦🇺",
            "Its droppings are shaped like little cubes.",
        ]),

        animal("Tapir", [
            "It has a short, flexible snout that looks like a tiny trunk.",
            "It uses its snout to grab leaves, fruit, and other plants.",
            "Its young have stripes and spots that help hide them.",
            "It has four toes on each front foot and three on each back foot.",
            "It is related to horses and rhinoceroses.",
        ], [
            "It is a forest animal with a short, bendy nose. 🐽",
            "Its babies have striped and spotted coats.",
        ]),

        animal("Anteater", [
            "It has a very long, narrow snout.",
            "It uses its long, sticky tongue to catch ants and termites.",
            "It has strong claws for opening insect nests.",
            "It has no teeth.",
            "Its large, bushy tail can help keep it warm.",
        ], [
            "It has a long snout and eats ants and termites. 🐜",
            "It catches insects with a long, sticky tongue.",
        ], ["giant anteater"]),

        animal("Okapi", [
            "Its back legs have black-and-white stripes.",
            "Its body is dark brown with a reddish color.",
            "It has a long, dark tongue that helps it pull leaves from branches.",
            "It lives in the rainforests of the Democratic Republic of the Congo.",
            "It is the closest living relative of the giraffe.",
        ], [
            "It has striped legs but is related to the giraffe. 🦒",
            "It is a shy forest animal from Central Africa.",
        ]),

        animal("Capybara", [
            "It is the largest living rodent.",
            "It has partly webbed feet that help it swim.",
            "It spends a lot of time in water to stay cool and escape danger.",
            "It has a short face, small ears, and almost no visible tail.",
            "It lives in groups near rivers, lakes, and wetlands in South America.",
        ], [
            "It is a large, calm-looking rodent that loves water. 🏞️",
            "It looks like a giant guinea pig and is an excellent swimmer.",
        ]),

        animal("Lemur", [
            "It lives naturally only on the island of Madagascar.",
            "Many kinds have long tails with black-and-white rings.",
            "It has large eyes that help it see in low light.",
            "It uses scent from glands to mark places and communicate.",
            "It spends time climbing and jumping between trees.",
        ], [
            "It is a tree-climbing animal found only in Madagascar. 🏝️",
            "King Julien from Madagascar is a ring-tailed one.",
        ]),
    ],
}