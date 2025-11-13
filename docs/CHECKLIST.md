# Developer & QA Checklist

## Setup & Installation
- [ ] Docker and Docker Compose installed
- [ ] Environment variables configured (.env file)
- [ ] Database migrations run successfully
- [ ] Superuser created
- [ ] Sample data loaded
- [ ] All services running (docker-compose ps)

## Backend Testing
- [ ] All pytest tests passing
- [ ] Test coverage >80%
- [ ] No linting errors
- [ ] API endpoints responding correctly
- [ ] Authentication working
- [ ] Permissions enforced correctly

## Frontend Testing
- [ ] React app builds successfully
- [ ] No console errors
- [ ] All pages render correctly
- [ ] Responsive design works
- [ ] Dark mode toggle works
- [ ] PWA manifest configured
- [ ] Service worker registered

## E2E Testing
- [ ] Kiosk flow: New visitor registration
- [ ] Kiosk flow: QR code scanning
- [ ] Kiosk flow: Pre-registered entry
- [ ] Reception flow: Approve/reject visits
- [ ] Reception flow: Check-in/out
- [ ] Host flow: Approve/reject visits
- [ ] Admin flow: Device management
- [ ] Admin flow: Template management

## Features Verification
- [ ] Visitor registration with photo
- [ ] QR code generation and scanning
- [ ] Visit approval workflow
- [ ] Check-in/check-out process
- [ ] Delivery tracking
- [ ] Device registration and heartbeat
- [ ] Real-time updates (WebSocket)
- [ ] Offline queue and sync
- [ ] Export functionality (CSV/XLSX/PDF)
- [ ] Dashboard statistics
- [ ] Audit logging

## Security
- [ ] PII encryption working
- [ ] JWT tokens expire correctly
- [ ] Role-based access control enforced
- [ ] CORS configured correctly
- [ ] SQL injection prevention verified
- [ ] XSS prevention verified
- [ ] CSRF protection enabled
- [ ] Secure password requirements

## Performance
- [ ] API response times <500ms (p95)
- [ ] Database queries optimized
- [ ] Static files served efficiently
- [ ] Frontend bundle size optimized
- [ ] Image compression applied
- [ ] Caching configured

## Accessibility
- [ ] Keyboard navigation works
- [ ] Screen reader compatible
- [ ] Color contrast meets WCAG AA
- [ ] Touch targets minimum 44px
- [ ] Focus indicators visible
- [ ] Alt text for images

## Documentation
- [ ] README updated
- [ ] API documentation complete
- [ ] Deployment guide written
- [ ] Code comments added
- [ ] Architecture diagram created

## Production Readiness
- [ ] Environment variables secured
- [ ] SSL/TLS configured
- [ ] Database backups scheduled
- [ ] Monitoring set up (Sentry)
- [ ] Logging configured
- [ ] Error handling comprehensive
- [ ] Graceful degradation for offline

## Browser Compatibility
- [ ] Chrome/Edge (latest)
- [ ] Firefox (latest)
- [ ] Safari (latest)
- [ ] Mobile browsers (iOS Safari, Chrome Android)

## Device Testing
- [ ] Desktop (1920x1080)
- [ ] Tablet (768x1024)
- [ ] Mobile (375x667)
- [ ] Kiosk mode (fullscreen)
- [ ] Camera access works
- [ ] QR scanner works

## Integration Testing
- [ ] Email sending works (SMTP)
- [ ] SMS sending works (if configured)
- [ ] File uploads work
- [ ] WebSocket connections stable
- [ ] Celery tasks execute
- [ ] Scheduled tasks run

## Data Management
- [ ] Data retention policy implemented
- [ ] Audit log retention working
- [ ] Export data accurate
- [ ] Backup/restore tested
- [ ] Migration rollback tested

## Final Checks
- [ ] All TODOs resolved
- [ ] No hardcoded credentials
- [ ] No debug code in production
- [ ] Version numbers updated
- [ ] Changelog updated
- [ ] License file included

