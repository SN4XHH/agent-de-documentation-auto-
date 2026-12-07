package notifications

import (
	"context"
	"fmt"
)

// Notification represents an outbound user notification.
type Notification struct {
	ID      string
	Channel string
	Target  string
	Message string
}

// Notifier dispatches notifications across channels.
type Notifier interface {
	Send(ctx context.Context, msg Notification) error
}

// EmailNotifier sends notifications via SMTP.
type EmailNotifier struct {
	SenderAddress string
}

// Send dispatches an email notification.
func (e *EmailNotifier) Send(ctx context.Context, msg Notification) error {
	fmt.Printf("Sending %s to %s\n", msg.ID, msg.Target)
	return nil
}
