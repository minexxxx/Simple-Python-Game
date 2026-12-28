# plaisio.py - ΕΤΟΙΜΟ ΠΛΑΙΣΙΟ για τα εργαστήρια Python με pygame
# Το αρχείο αυτό πρέπει να βρίσκεται στον ΙΔΙΟ φάκελο με το πρόγραμμά σας.
# Δεν χρειάζεται να το καταλάβετε ακόμη: θα το ανοίξουμε και θα το εξηγήσουμε στην άσκηση Ε17.

import pygame                                   # η βιβλιοθήκη για γραφικά και παιχνίδια

MAVRO = (0, 0, 0)                         # έτοιμα χρώματα: (κόκκινο, πράσινο, μπλε) από 0 έως 255
LEFKO = (255, 255, 255)                         # άσπρο = όλα στο μέγιστο
KOKKINO = (220, 40, 40)                         # κόκκινο
PRASINO = (40, 180, 70)                         # πράσινο
MPLE = (50, 110, 230)                           # μπλε
KITRINO = (250, 210, 40)                        # κίτρινο
PORTOKALI = (250, 140, 30)                      # πορτοκαλί
MOV = (150, 80, 200)                            # μοβ
GKRI = (130, 130, 130)                          # γκρι
SKOURO_MPLE = (15, 20, 50)                      # σκούρο μπλε, καλό για φόντο

_roloi = None                                   # το ρολόι που κρατά σταθερή την ταχύτητα
_symvanta = []                                  # ό,τι έκανε ο χρήστης στο τελευταίο καρέ
_grammatoseires = {}                         # γραμματοσειρές που έχουν ήδη φτιαχτεί (ανά μέγεθος)


def anoixe_parathyro(platos=800, ypsos=600, titlos="Το παιχνίδι μου"):
    """Ανοίγει το παράθυρο και επιστρέφει την οθόνη πάνω στην οποία ζωγραφίζουμε."""
    global _roloi                               # θα αλλάξουμε τη μεταβλητή _roloi του αρχείου
    pygame.init()                               # ξεκινά την pygame
    othoni = pygame.display.set_mode((platos, ypsos))   # δημιουργεί το παράθυρο: (πλάτος, ύψος) σε pixel
    pygame.display.set_caption(titlos)          # κείμενο στη γραμμή τίτλου
    _roloi = pygame.time.Clock()                # δημιουργεί το ρολόι
    return othoni                               # δίνει πίσω την οθόνη


def trexei(kare_ana_defterolepto=60):
    """Δείχνει ό,τι ζωγραφίσαμε και επιστρέφει True όσο το παράθυρο μένει ανοιχτό."""
    global _symvanta                            # θα αλλάξουμε τη λίστα των συμβάντων
    pygame.display.flip()                       # εμφανίζει στην οθόνη το καρέ που ζωγραφίσαμε
    _roloi.tick(kare_ana_defterolepto)          # περιμένει ώστε να έχουμε 60 καρέ το δευτερόλεπτο
    _symvanta = pygame.event.get()              # διαβάζει ό,τι έκανε ο χρήστης
    for symvan in _symvanta:                    # εξετάζουμε τα συμβάντα ένα-ένα
        kleisimo = symvan.type == pygame.QUIT   # πάτησε το Χ του παραθύρου;
        if symvan.type == pygame.KEYDOWN and symvan.key == pygame.K_ESCAPE:
            kleisimo = True                     # το πλήκτρο ESC κλείνει επίσης το παράθυρο
        if kleisimo:                            # αν ζητήθηκε κλείσιμο
            pygame.quit()                       # κλείνει την pygame
            return False                        # False: ο βρόχος while σταματά
    return True                                 # True: ο βρόχος while συνεχίζει


def patimeno(pliktro):
    """True όσο ο χρήστης ΚΡΑΤΑ πατημένο το πλήκτρο, π.χ. patimeno(pygame.K_RIGHT)."""
    return pygame.key.get_pressed()[pliktro]    # ρωτά την pygame για την κατάσταση του πλήκτρου


def molis_patithike(pliktro):
    """True μόνο τη στιγμή που πατήθηκε το πλήκτρο (μία φορά για κάθε πάτημα)."""
    for symvan in _symvanta:                    # ψάχνουμε στα συμβάντα του καρέ
        if symvan.type == pygame.KEYDOWN and symvan.key == pliktro:
            return True                         # βρέθηκε πάτημα αυτού του πλήκτρου
    return False                                # δεν πατήθηκε σε αυτό το καρέ


def pontiki():
    """Επιστρέφει τη θέση του ποντικιού ως πλειάδα (x, y)."""
    return pygame.mouse.get_pos()               # η pygame δίνει τη θέση του δείκτη


def klik():
    """True μόνο τη στιγμή που ο χρήστης έκανε κλικ με το ποντίκι."""
    for symvan in _symvanta:                    # ψάχνουμε στα συμβάντα του καρέ
        if symvan.type == pygame.MOUSEBUTTONDOWN:
            return True                         # βρέθηκε κλικ
    return False                                # δεν έγινε κλικ σε αυτό το καρέ


def grammata():
    """Επιστρέφει το κείμενο που πληκτρολόγησε ο χρήστης σε αυτό το καρέ (0 ή 1 γράμμα)."""
    keimeno = ""                                # ξεκινάμε με άδειο κείμενο
    for symvan in _symvanta:                    # ψάχνουμε στα συμβάντα του καρέ
        if symvan.type == pygame.KEYDOWN and symvan.unicode.isprintable():
            keimeno = keimeno + symvan.unicode  # προσθέτουμε το γράμμα που πατήθηκε
    return keimeno                              # δίνουμε πίσω το κείμενο


def grapse(othoni, keimeno, x, y, megethos=32, xroma=LEFKO):
    """Γράφει κείμενο στην οθόνη, με την πάνω αριστερή γωνία του στη θέση (x, y)."""
    if megethos not in _grammatoseires:         # αν δεν έχουμε γραμματοσειρά σε αυτό το μέγεθος
        _grammatoseires[megethos] = pygame.font.SysFont("dejavusans", megethos)   # τη φτιάχνουμε
    # γραμματοσειρά.render(κείμενο, ομαλά_άκρα, χρώμα)
    #   str(keimeno) = το κείμενο (η str() μετατρέπει και αριθμούς σε κείμενο)
    #   True         = ομαλά άκρα στα γράμματα (με False φαίνονται "σκαλοπάτια")
    #   xroma        = το χρώμα των γραμμάτων
    eikona = _grammatoseires[megethos].render(str(keimeno), True, xroma)  # κείμενο σε εικόνα
    othoni.blit(eikona, (x, y))                 # (τι κολλάμε, (x, y) πάνω αριστερή γωνία) πάνω στην οθόνη