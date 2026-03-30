class ListNode {
    constructor(val) {
        this.val = val;
        this.prev = null;
        this.next = null;
    }
}

class Deque {
    constructor() {
        this.left = new ListNode(-1)
        this.right = new ListNode(-1)
        this.left.next = this.right;
        this.right.prev = this.left;
    }

    /**
     * @return {boolean}
     */
    isEmpty() {
        return this.left.next === this.right;
    }

    /**
     * @param {number} value
     */
    append(value) {
        const newNode = new ListNode(value);
        newNode.prev = this.right.prev;
        newNode.next = this.right;
        this.right.prev.next = newNode;
        this.right.prev = newNode;
    }

    /**
     * @param {number} value
     * @return {void}
     */
    appendleft(value) {
        const newNode = new ListNode(value);
        newNode.next = this.left.next;
        newNode.prev = this.left;
        this.left.next.prev = newNode;
        this.left.next = newNode;
    }

    /**
     * @return {void}
     */
    pop() {
        if (this.isEmpty()) {
            return -1;
        }

        const poppedNode = this.right.prev;
        const prevNodePopped = poppedNode.prev;
        const poppedNodeValue = poppedNode.val

        this.right.prev = prevNodePopped;
        prevNodePopped.next = this.right;

        return poppedNodeValue
    }

    /**
     * @return {number}
     */
    popleft() {
        if (this.isEmpty()) {
            return -1
        }

        const poppedNode = this.left.next;
        const poppedNodeNext = poppedNode.next;
        const poppedNodeValue = poppedNode.val;

        this.left.next = poppedNodeNext;
        poppedNodeNext.prev = this.left;

        return poppedNodeValue
    }
}
