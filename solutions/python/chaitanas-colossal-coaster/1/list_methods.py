def add_me_to_the_queue(express_queue, normal_queue, ticket_type, person_name):
    """Menambahkan nama orang ke antrian ekspres atau normal berdasarkan jenis tiket."""
    if ticket_type == 1:
        express_queue.append(person_name)
        return express_queue
    elif ticket_type == 0:
        normal_queue.append(person_name)
        return normal_queue
def find_my_friend(queue, friend_name):
    """Mencari posisi indeks teman di dalam antrian."""
    return queue.index(friend_name)
def add_me_with_my_friends(queue, index, person_name):
    """Menyisipkan nama ke dalam antrian pada indeks tertentu."""
    queue.insert(index, person_name)
    return queue
def remove_the_mean_person(queue, person_name):
    """Menghapus nama tertentu dari antrian."""
    queue.remove(person_name)
    return queue
def how_many_namefellows(queue, person_name):
    """Menghitung berapa kali nama tertentu muncul dalam antrian."""
    return queue.count(person_name)
def remove_the_last_person(queue):
    """Menghapus dan mengembalikan nama orang terakhir di antrian."""
    return queue.pop()
def sorted_names(queue):
    """Mengembalikan salinan antrian yang sudah diurutkan berdasarkan abjad."""
    return sorted(queue)
