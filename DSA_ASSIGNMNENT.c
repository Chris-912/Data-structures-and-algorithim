7. C Program for Deque Implementation

#define MAX 100
int deque[MAX];
int left = -1, right = -1;

// a. Front insertion
void insertFront(int key) {
    if ((left == 0 && right == MAX - 1) || (left == right + 1)) {
        printf("Overflow\n");
        return;
    }
    if (left == -1) {
        left = 0;
        right = 0;
    } else if (left == 0) {
        left = MAX - 1;
    } else {
        left = left - 1;
    }
    deque[left] = key;
}

// b. Rear insertion
void insertRear(int key) {
    if ((left == 0 && right == MAX - 1) || (left == right + 1)) {
        printf("Overflow\n");
        return;
    }
    if (left == -1) {
        left = 0;
        right = 0;
    } else if (right == MAX - 1) {
        right = 0;
    } else {
        right = right + 1;
    }
    deque[right] = key;
}

// c. Front deletion
void deleteFront() {
    if (left == -1) {
        printf("Underflow\n");
        return;
    }
    if (left == right) {
        left = -1;
        right = -1;
    } else if (left == MAX - 1) {
        left = 0;
    } else {
        left = left + 1;
    }
}

// d. Rear deletion
void deleteRear() {
    if (left == -1) {
        printf("Underflow\n");
        return;
    }
    if (left == right) {
        left = -1;
        right = -1;
    } else if (right == 0) {
        right = MAX - 1;
    } else {
        right = right - 1;
    }
}