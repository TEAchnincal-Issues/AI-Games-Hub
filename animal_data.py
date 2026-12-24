"""Animal Knowledge Base for Guess the Animal."""
def animal(name, clues, hints, aliases=None):
 return {
   "name":name,
    "aliases":aliases or [],
    "clues":clues,
    "hints":hints
 }
ANIMALS={
    "easy": [
        animal("Cat", [
            "It is often found living close to humans.",
            "It can move quietly without making much noise.",
            "It uses its body to communicate in different ways.",
            "It enjoys resting in warm and comfortable places.",
            "It has whiskers and sharp retractable claws."
        ], ["It often says meow.", "Many people keep it as a pet."], ["kitten"]),
        animal("Dog", [
            "It is known for its strong social bonds.",
            "It can learn commands through training.",
            "It has a very strong sense of smell.",
            "It communicates using sounds and body movements.",
            "It is often used to help people in different jobs."
        ], ["It often says woof or bark.", "It is known as man's best friend."], ["puppy"]),
        animal("Lion", [
            "It lives in groups called prides.",
            "It is a powerful hunter.",
            "It spends much of the day resting.",
            "It is native to parts of Africa and India.",
            "Adult males usually have a large mane."
        ], ["It is often called the king of the jungle.", "It is a large wild cat with a mane."]),
        animal("Elephant", [
            "It has a very strong memory.",
            "It lives in close family groups.",
            "It uses its body to communicate.",
            "It needs large amounts of food and water.",
            "It has a long trunk and large ears."
        ], ["It can use its trunk to pick up objects.", "It is the largest living land animal."]),
        animal("Rabbit", [
            "It is usually active around dawn and dusk.",
            "It can move very quickly by jumping.",
            "It has a wide field of vision.",
            "It eats plants and vegetables.",
            "It has long ears and strong back legs."
        ], ["It is famous for eating carrots in cartoons.", "It is a small animal that hops."], ["bunny"]),
        animal("Penguin", [
            "It spends much of its life near the ocean.",
            "It lives in groups.",
            "It cannot fly through the air.",
            "It uses its body to move efficiently in water.",
            "It has a black-and-white body and flipper-like wings."
        ], ["It is a bird that swims instead of flying.", "It is strongly associated with Antarctica."]),
        animal("Giraffe", [
            "It can see far across open landscapes.",
            "It feeds on parts of plants that other animals cannot easily reach.",
            "It has a unique pattern on its body.",
            "It is native to Africa.",
            "It has an extremely long neck and legs."
        ], ["It can reach leaves high in trees.", "It is the tallest living land animal."]),
        animal("Zebra", [
            "It lives in groups in open grasslands.",
            "Its appearance helps it blend into a moving group.",
            "It is closely related to horses.",
            "Each individual has a unique pattern.",
            "Its body is covered in black and white stripes."
        ], ["It looks like a horse with stripes.", "It is famous for its black-and-white pattern."]),
        animal("Monkey", [
            "It is highly social and often lives in groups.",
            "It can use its hands to handle objects.",
            "Some types spend most of their time in trees.",
            "It can learn by observing others.",
            "Many types have long tails."
        ], ["It is known for climbing and swinging between trees.", "It is a primate often seen eating bananas in cartoons."]),
        animal("Bear", [
            "It has a strong sense of smell.",
            "Some types spend cold seasons in dens.",
            "It can live in forests and mountainous areas.",
            "Its diet can include plants, insects, and meat.",
            "It has a large body and thick fur."
        ], ["Some types are famous for catching fish in rivers.", "It is a large furry animal often shown with honey."]),
        animal("Tiger", [
            "It usually lives alone.",
            "It is a skilled swimmer.",
            "It is an important predator in its habitat.",
            "It has a powerful body and strong jaws.",
            "It has orange fur with dark stripes."
        ], ["It is a large wild cat with stripes.", "It is one of the biggest members of the cat family."]),
        animal("Dolphin", [
            "It is known for its intelligence.",
            "It lives in social groups.",
            "It uses sound to understand its surroundings.",
            "It needs to come to the surface to breathe.",
            "It has a streamlined body and a curved mouth."
        ], ["It communicates using clicks and whistles.", "It is a smart marine mammal often seen jumping out of water."]),
        animal("Horse", [
            "It can run at high speeds.",
            "It has been important in human history.",
            "It communicates using sounds and body language.",
            "It is a plant-eating animal.",
            "It has hooves and a long mane."
        ], ["People can ride it.", "It is commonly used in races and riding."]),
        animal("Cow", [
            "It usually lives in groups.",
            "It spends much of its day eating plants.",
            "It has a complex digestive system.",
            "It is commonly raised on farms.",
            "It produces milk and has four stomach compartments."
        ], ["It is a farm animal that says moo.", "People commonly get milk from it."], ["cattle"]),
        animal("Sheep", [
            "It usually stays close to its group.",
            "It is raised in many countries.",
            "It feeds mainly on grass.",
            "Its coat needs regular care in many breeds.",
            "It has thick wool that can be used to make clothes."
        ], ["It is known for producing wool.", "It is a farm animal that says baa."])
    ],

    "medium": [
        animal("Kangaroo", [
            "It moves using powerful back legs.",
            "It can travel long distances while moving.",
            "It is native to Australia.",
            "Its tail helps it balance.",
            "Females carry their young in a pouch."
        ], ["Its baby is called a joey.", "It carries its baby in a pouch."]),
        animal("Flamingo", [
            "It often gathers in very large groups.",
            "It feeds in shallow water.",
            "Its unusual feeding method involves turning its head.",
            "Its color comes partly from its diet.",
            "It has long legs, a curved bill, and pink feathers."
        ], ["It often stands on one leg.", "It is a tall pink bird."]),
        animal("Owl", [
            "It can turn its head much farther than humans can.",
            "It has excellent hearing.",
            "It can move very quietly while hunting.",
            "It often rests during daylight.",
            "It has large forward-facing eyes."
        ], ["It is famous for saying hoo hoo.", "It is a bird that is often active at night."]),
        animal("Fox", [
            "It is usually cautious around unfamiliar animals.",
            "It can adapt to many different environments.",
            "It uses its hearing to locate small animals.",
            "It is known for being clever in stories.",
            "It has a pointed face and a bushy tail."
        ], ["It is a wild animal related to dogs.", "It often has reddish fur and a bushy tail."]),
        animal("Camel", [
            "It can survive in environments with little water.",
            "It has special adaptations for harsh conditions.",
            "It can close its nostrils during sandstorms.",
            "It has broad feet that help it walk on soft ground.",
            "It is known for its humps."
        ], ["It is commonly associated with deserts.", "It is sometimes called the ship of the desert."]),
        animal("Koala", [
            "It spends most of its time resting.",
            "It is a tree-dwelling animal.",
            "It has a very limited diet.",
            "It is native to Australia.",
            "It mainly eats eucalyptus leaves."
        ], ["It sleeps for many hours each day.", "It is a furry Australian animal often mistaken for a bear."]),
        animal("Panda", [
            "It belongs to the bear family.",
            "It spends much of its day eating.",
            "It has a special wrist bone that helps it hold food.",
            "It is native to mountain forests in China.",
            "It is famous for its black-and-white fur and bamboo diet."
        ], ["It mainly eats bamboo.", "It is a black-and-white bear."], ["giant panda"]),
        animal("Wolf", [
            "It often works with others when hunting.",
            "It communicates over long distances.",
            "It has a strong social structure.",
            "It is an ancestor of domestic dogs.",
            "It is known for howling."
        ], ["It is often associated with packs.", "It is a wild relative of the dog."]),
        animal("Eagle", [
            "It can spot small animals from far away.",
            "It builds large nests.",
            "It is a powerful bird of prey.",
            "It has strong feet and curved claws.",
            "It has a hooked beak and broad wings."
        ], ["It is a symbol of strength in many cultures.", "It is a large bird with excellent eyesight."]),
        animal("Crocodile", [
            "It can remain still for long periods.",
            "It is an excellent swimmer.",
            "It has a powerful bite.",
            "It often lives in rivers and wetlands.",
            "Its eyes and nostrils are positioned on top of its head."
        ], ["It is a large reptile with a long snout.", "It looks like an alligator but belongs to a different group."]),
        animal("Octopus", [
            "It is known for solving problems.",
            "It can squeeze through very small spaces.",
            "It can change its appearance to blend in.",
            "It has a soft body and no internal skeleton.",
            "It has eight arms with suckers."
        ], ["It can release ink to escape danger.", "It is a sea animal with eight arms."]),
        animal("Seal", [
            "It spends time both on land and in water.",
            "It uses its body shape to swim efficiently.",
            "It often rests in groups.",
            "It has a thick layer of fat that helps keep it warm.",
            "It has flippers instead of ordinary legs."
        ], ["It is often seen resting on beaches or ice.", "It is a marine mammal with flippers and whiskers."]),
        animal("Peacock", [
            "It uses its appearance during courtship.",
            "It spends much of its time on the ground.",
            "It can fly short distances.",
            "It is native to parts of South Asia.",
            "The male has a large colorful fan of feathers."
        ], ["It spreads its colorful feathers like a fan.", "It is famous for its beautiful tail."], ["peafowl"]),
        animal("Squirrel", [
            "It is quick and agile.",
            "It often stores food for later.",
            "It can climb trees very well.",
            "It uses its tail to help with balance.",
            "It is known for collecting nuts."
        ], ["It is often seen in parks climbing trees.", "It is a small animal famous for collecting acorns and nuts."]),
        animal("Hedgehog", [
            "It is usually active at night.",
            "It curls into a ball when threatened.",
            "It searches for food close to the ground.",
            "It has a strong sense of smell.",
            "Its back is covered with short, sharp spines."
        ], ["It protects itself by rolling into a ball.", "It is a small animal covered in spines."])
    ],

    "hard": [
        animal("Platypus", [
            "It spends time searching for food underwater.",
            "It can detect electrical signals from prey.",
            "It is native to eastern Australia.",
            "It is one of the few mammals that lay eggs.",
            "It has a bill resembling that of a duck."
        ], ["It lays eggs despite being a mammal.", "It has a duck-like bill and webbed feet."], ["duck billed platypus"]),
        animal("Chameleon", [
            "It can move each eye independently.",
            "It uses a special way to catch distant prey.",
            "Its feet are adapted for gripping branches.",
            "It can change color for communication and temperature regulation.",
            "It has a long, sticky tongue."
        ], ["It is famous for changing its skin color.", "It is a lizard with eyes that can look in different directions."]),
        animal("Armadillo", [
            "It often searches for insects underground.",
            "It has strong claws for digging.",
            "It is native to the Americas.",
            "Its body is protected by bony plates.",
            "Some species can roll into a ball."
        ], ["Its name is associated with being armored.", "It is a mammal with a protective shell-like covering."]),
        animal("Meerkat", [
            "It lives in groups with cooperative behavior.",
            "Some members watch for danger while others search for food.",
            "It lives in dry regions of southern Africa.",
            "It spends a lot of time digging.",
            "It often stands upright to look around."
        ], ["It is famous for standing on its hind legs like a lookout.", "It is a small mammal that lives in groups in the desert."]),
        animal("Sloth", [
            "It has a very low metabolic rate.",
            "It spends most of its life hanging from branches.",
            "It is an excellent swimmer despite moving slowly on land.",
            "It lives in Central and South American forests.",
            "It moves very slowly and has long curved claws."
        ], ["It is famous for moving extremely slowly.", "It spends much of its life hanging upside down from trees."]),
        animal("Porcupine", [
            "It is generally active at night.",
            "It uses a defensive strategy rather than chasing predators.",
            "It can climb trees in some species.",
            "It is a rodent.",
            "Its body is covered with sharp protective quills."
        ], ["Its body has sharp quills for protection.", "It is a rodent that looks somewhat like a spiky hedgehog."]),
        animal("Narwhal", [
            "It lives in cold Arctic waters.",
            "It is a type of toothed whale.",
            "It can dive to great depths.",
            "It uses sound to navigate underwater.",
            "Males often have a long spiral tusk."
        ], ["It is sometimes called the unicorn of the sea.", "It is an Arctic whale with a long spiral tusk."]),
        animal("Axolotl", [
            "It can regrow several parts of its body.",
            "It usually remains in water throughout its life.",
            "It is native to lakes around Mexico City.",
            "It is a type of salamander.",
            "It has feathery external gills around its head."
        ], ["It is famous for regenerating lost limbs.", "It is an aquatic salamander with external gills."]),
        animal("Pangolin", [
            "It is mostly active at night.",
            "It uses a long tongue to collect food.",
            "It has no teeth.",
            "It curls into a tight ball when threatened.",
            "Its body is covered with overlapping keratin scales."
        ], ["It is the only mammal covered in large protective scales.", "It feeds mainly on ants and termites."]),
        animal("Wombat", [
            "It is a strong digger.",
            "It is mostly active during the night.",
            "It is native to Australia.",
            "It has a backward-facing pouch.",
            "It is known for producing cube-shaped droppings."
        ], ["Its droppings are famously cube-shaped.", "It is a short-legged Australian marsupial."]),
        animal("Tapir", [
            "It is a strong swimmer.",
            "It often feeds on leaves and fruit.",
            "It lives in forests and wetlands.",
            "It is related to horses and rhinoceroses.",
            "It has a short, flexible snout."
        ], ["It looks a little like a pig with a short trunk.", "It is a forest mammal with a flexible nose."]),
        animal("Anteater", [
            "It has a very specialized diet.",
            "It uses its strong claws to open insect nests.",
            "It has a long tongue that can move quickly.",
            "It has a long snout and no teeth.",
            "It mainly feeds on ants and termites."
        ], ["Its name describes its favorite food.", "It uses a long sticky tongue to eat ants."], ["giant anteater"]),
        animal("Okapi", [
            "It is difficult to spot in its natural habitat.",
            "It has a long tongue that helps it reach leaves.",
            "It lives in dense forests in central Africa.",
            "It is closely related to giraffes.",
            "It has zebra-like stripes on its legs."
        ], ["It is related to the giraffe but has striped legs.", "It is a rare forest animal from the Democratic Republic of the Congo."]),
        animal("Capybara", [
            "It is highly social and often lives in groups.",
            "It spends much of its time near water.",
            "It can remain underwater for several minutes.",
            "It is native to South America.",
            "It is the world's largest living rodent."
        ], ["It is a very large rodent that loves water.", "It is famous for its calm behavior and social nature."]),
        animal("Lemur", [
            "It is native to an island off the coast of Africa.",
            "It uses scent to communicate.",
            "It can move through trees using strong limbs.",
            "Many species are active during the day.",
            "It often has a long tail and large eyes."
        ], ["It is strongly associated with Madagascar.", "It is a primate often recognized by its ringed tail."])
    ]
}