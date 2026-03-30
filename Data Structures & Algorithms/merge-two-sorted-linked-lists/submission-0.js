/**
 * Definition for singly-linked list.
 * class ListNode {
 *     constructor(val = 0, next = null) {
 *         this.val = val;
 *         this.next = next;
 *     }
 * }
 */

class Solution {
    /**
     * @param {ListNode} list1
     * @param {ListNode} list2
     * @return {ListNode}
     */
    mergeTwoLists(list1, list2) {
        // initialize new node, set it as temporary head
        // set current as a pointer that points to new head
        let newHead = new ListNode(0);
        let curr = newHead;

        // while list1 and list2 are neither null
        while (list1 && list2) {
            // if list1 value is less than or equal to list2
            // set the curr.next of the new node to list1 
            // modify list1 to start at list1.next 
            if (list1.val <= list2.val) {
                curr.next = list1;
                list1 = list1.next;
            } 
            // else, if list2 value is greater than list1
            // set the curr.next of the linked list to list2
            // modify list2 list to start at next node of list2, list2.next
            else {
                curr.next = list2;
                list2 = list2.next;
            }

            // after the conditional, move the current pointer to the newly added node
            curr = curr.next

            // repeat loop
        }

        // once loop is broken, get the remaining node from either list
        // this is because the loop breaks when either list1 or list2 is null
        // if one of them is null, then the other list still has nodes in them
        // set curr.next to that remaining node from whichever list is still alive
        curr.next = list1 || list2

        // return newHead.next because newHead is initialized to 0,
        // we want to return the head of the newly merged list, which started at 1
        return newHead.next
    }
    
}
