/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    int getLength(ListNode* head){
        int res = 0;
        while(head){
            res += 1;
            head = head->next;
        }
        return res;
    }

    ListNode* removeNthFromEnd(ListNode* head, int n) {
        int target = getLength(head) - n;
        int count = 0;
        ListNode* curr = head;
        ListNode* prev = nullptr;

        if (target == 0){
            ListNode* newHead = head->next;
            head->next = nullptr;
            return newHead;
        }

        while(curr){
            if(count == target){
                prev->next = curr->next;
                curr->next = nullptr;
                return head;
            }
            count++;
            prev = curr;
            curr = curr->next;
        }

        
    }
};
